from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from courses.models import Category, Course
from orders.models import (
    Cart,
    CartItem,
    Combo,
    FlashSale,
    GiftCode,
    Order,
    OrderItem,
    Referral,
    Voucher,
)
from orders.services.cart_service import (
    CartError,
    add_course_to_cart,
    get_cart_summary,
    remove_course_from_cart,
)
from orders.services.gift_service import (
    GiftCodeError,
    create_gift_order,
    redeem_gift_code,
)
from orders.services.order_service import (
    create_combo_order,
    create_order_from_cart,
    expire_overdue_orders,
)
from orders.services.pricing_service import (
    calculate_edu_discount,
    calculate_order_pricing,
    get_effective_price,
)
from orders.services.referral_service import (
    ReferralError,
    get_or_create_referral_code,
    register_referral,
    reward_referral_on_first_paid_order,
)
from orders.services.voucher_service import (
    VoucherError,
    calculate_voucher_discount,
    consume_voucher,
    validate_voucher,
)
from payments.models import Wallet
from payments.services.wallet_service import pay_order_with_wallet

User = get_user_model()


class OrderModelsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="student@example.edu.vn",
            password="StrongPassword123!",
        )
        self.instructor = User.objects.create_user(
            email="instructor-model@learnhub.vn",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="Web Dev")
        self.course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Django Thực Chiến",
            price=Decimal("500000"),
            status=Course.Status.PUBLISHED,
        )

    def test_cart_item_prevents_duplicate_course(self):
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(cart=cart, course=self.course)

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                CartItem.objects.create(cart=cart, course=self.course)

    def test_voucher_enforces_usage_limit_constraint(self):
        now = timezone.now()
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Voucher.objects.create(
                    code="OVERLIMIT",
                    discount_percent=20,
                    max_discount_amount=Decimal("100000"),
                    valid_from=now,
                    valid_until=now + timedelta(days=7),
                    usage_limit=5,
                    used_count=6,
                )

    def test_order_and_item_snapshot_happy_path(self):
        order = Order.objects.create(
            order_code="LH20261223001",
            user=self.user,
            subtotal_amount=Decimal("500000"),
            edu_discount_amount=Decimal("50000"),
            total_amount=Decimal("450000"),
        )
        item = OrderItem.objects.create(
            order=order,
            course=self.course,
            course_title_snapshot="Django Thực Chiến",
            original_price_snapshot=Decimal("500000"),
            unit_price_snapshot=Decimal("500000"),
        )

        self.assertEqual(order.status, Order.Status.PENDING)
        self.assertEqual(item.unit_price_snapshot, Decimal("500000"))
        self.assertGreater(order.expires_at, order.created_at)

    def test_order_code_rejects_non_alphanumeric_characters(self):
        order = Order(
            order_code="LH-2026-001",
            user=self.user,
            total_amount=Decimal("100000"),
        )
        with self.assertRaises(ValidationError):
            order.full_clean()


class VoucherAndEduScholarshipTests(TestCase):
    def setUp(self):
        self.edu_user = User.objects.create_user(
            email="sv@hcmus.edu.vn",
            password="StrongPassword123!",
        )
        self.normal_user = User.objects.create_user(
            email="learner@gmail.com",
            password="StrongPassword123!",
        )
        self.instructor = User.objects.create_user(
            email="instructor@learnhub.vn",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="Lập trình")
        self.course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Django Pro",
            price=Decimal("1000000"),
            status=Course.Status.PUBLISHED,
        )
        now = timezone.now()
        self.voucher = Voucher.objects.create(
            code="SAVE20",
            discount_percent=20,
            max_discount_amount=Decimal("150000"),
            valid_from=now - timedelta(hours=1),
            valid_until=now + timedelta(days=3),
            usage_limit=2,
            used_count=0,
            is_active=True,
        )

    def test_voucher_respects_percent_and_max_cap(self):
        discount = calculate_voucher_discount(self.voucher, Decimal("1000000"))
        self.assertEqual(discount, Decimal("150000"))  # 20% = 200k, capped at 150k

    def test_expired_and_exhausted_vouchers_are_rejected(self):
        now = timezone.now()
        expired = Voucher.objects.create(
            code="EXPIRED",
            discount_percent=10,
            max_discount_amount=Decimal("50000"),
            valid_from=now - timedelta(days=5),
            valid_until=now - timedelta(days=1),
            usage_limit=10,
        )
        with self.assertRaises(VoucherError):
            validate_voucher(expired.code, user=self.normal_user)

        # Consume both allowed slots atomically; 3rd must fail
        consume_voucher("SAVE20", user=self.normal_user)
        consume_voucher("SAVE20", user=self.edu_user)
        self.voucher.refresh_from_db()
        self.assertEqual(self.voucher.used_count, 2)

        with self.assertRaises(VoucherError):
            consume_voucher("SAVE20", user=self.normal_user)

    @override_settings(
        EDU_SCHOLARSHIP_DISCOUNT_PERCENT=10,
        EDU_SCHOLARSHIP_MAX_DISCOUNT=100000,
    )
    def test_edu_scholarship_applies_only_to_edu_vn_with_cap(self):
        # Normal user gets 0 edu discount
        self.assertEqual(calculate_edu_discount(self.normal_user, Decimal("1000000")), Decimal("0"))
        # .edu.vn user gets 10% capped at 100,000
        self.assertEqual(calculate_edu_discount(self.edu_user, Decimal("2000000")), Decimal("100000"))

        breakdown = calculate_order_pricing(
            self.edu_user,
            [self.course],
            voucher_code="SAVE20",
        )
        # 1,000,000 - 150,000 voucher = 850,000 -> 10% edu = 85,000 -> total 765,000
        self.assertEqual(breakdown.subtotal_amount, Decimal("1000000"))
        self.assertEqual(breakdown.voucher_discount_amount, Decimal("150000"))
        self.assertEqual(breakdown.edu_discount_amount, Decimal("85000"))
        self.assertEqual(breakdown.total_amount, Decimal("765000"))

    def test_cart_view_apply_voucher_and_checkout(self):
        cart = Cart.objects.create(user=self.edu_user)
        CartItem.objects.create(cart=cart, course_id=self.course.pk)

        self.client.force_login(self.edu_user)
        res_apply = self.client.post(
            reverse("orders:cart"),
            {"action": "apply_voucher", "voucher_code": "save20"},
        )
        self.assertEqual(res_apply.status_code, 302)

        res_checkout = self.client.post(reverse("orders:cart"), {"action": "checkout"})
        self.assertEqual(res_checkout.status_code, 302)

        order = Order.objects.get(user=self.edu_user)
        self.assertEqual(order.voucher, self.voucher)
        self.assertEqual(order.voucher_discount_amount, Decimal("150000"))
        self.assertGreater(order.edu_discount_amount, Decimal("0"))
        self.voucher.refresh_from_db()
        self.assertEqual(self.voucher.used_count, 1)
        self.assertEqual(CartItem.objects.filter(cart=cart).count(), 0)


class ComboAndFlashSaleTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="buyer@gmail.com",
            password="StrongPassword123!",
        )
        self.instructor = User.objects.create_user(
            email="teacher@learnhub.vn",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="Backend")
        self.course_a = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Python Fundamentals",
            price=Decimal("500000"),
            status=Course.Status.PUBLISHED,
        )
        self.course_b = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="PostgreSQL Mastery",
            price=Decimal("600000"),
            status=Course.Status.PUBLISHED,
        )

    def test_get_effective_price_uses_flash_sale_and_reverts_when_expired(self):
        now = timezone.now()
        sale = FlashSale.objects.create(
            course=self.course_a,
            title="Flash Sale Cuối Tuần",
            sale_price=Decimal("299000"),
            starts_at=now - timedelta(hours=1),
            ends_at=now + timedelta(hours=2),
            is_active=True,
        )
        # During flash sale
        self.assertEqual(get_effective_price(self.course_a, at=now), Decimal("299000"))
        # Before flash sale starts
        self.assertEqual(
            get_effective_price(self.course_a, at=now - timedelta(hours=2)),
            Decimal("500000"),
        )
        # After flash sale ends -> automatically reverts to original price
        self.assertEqual(
            get_effective_price(self.course_a, at=sale.ends_at + timedelta(seconds=1)),
            Decimal("500000"),
        )

    def test_combo_pricing_and_order_creation(self):
        combo = Combo.objects.create(
            title="Combo Backend Full",
            combo_price=Decimal("799000"),
            is_active=True,
        )
        combo.courses.set([self.course_a, self.course_b])

        self.assertEqual(combo.original_total_price(), Decimal("1100000"))
        self.assertEqual(combo.savings_amount(), Decimal("301000"))

        order = create_combo_order(self.user, combo)
        self.assertEqual(order.subtotal_amount, Decimal("799000"))
        self.assertEqual(order.total_amount, Decimal("799000"))
        self.assertEqual(order.items.count(), 2)
        self.assertEqual(
            sum(item.unit_price_snapshot for item in order.items.all()),
            Decimal("799000"),
        )

        # Promotions page renders combos and flash sales
        res = self.client.get(reverse("orders:promotions"))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Combo Backend Full")


class ReferralTests(TestCase):
    def setUp(self):
        self.referrer = User.objects.create_user(
            email="referrer@gmail.com",
            password="StrongPassword123!",
        )
        self.referee = User.objects.create_user(
            email="referee@gmail.com",
            password="StrongPassword123!",
        )
        self.stranger = User.objects.create_user(
            email="stranger@gmail.com",
            password="StrongPassword123!",
        )
        self.instructor = User.objects.create_user(
            email="gv@learnhub.vn",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="AI")
        self.course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="AI Foundations",
            price=Decimal("400000"),
            status=Course.Status.PUBLISHED,
        )

    def test_referral_rewards_both_users_once_on_first_paid_order(self):
        ref_code = get_or_create_referral_code(self.referrer)
        referral = register_referral(self.referee, ref_code.code)
        self.assertEqual(referral.status, Referral.Status.PENDING)

        # Create first order and pay via wallet -> triggers order_paid signal -> rewards both
        Wallet.objects.create(user=self.referee, balance=Decimal("1000000"))
        cart = Cart.objects.create(user=self.referee)
        CartItem.objects.create(cart=cart, course_id=self.course.pk)
        order1 = create_order_from_cart(self.referee)

        with self.captureOnCommitCallbacks(execute=True):
            pay_order_with_wallet(self.referee, order1)

        referral.refresh_from_db()
        self.assertEqual(referral.status, Referral.Status.REWARDED)
        self.assertEqual(referral.first_order, order1)
        self.assertIsNotNone(referral.referrer_voucher)
        self.assertIsNotNone(referral.referee_voucher)
        self.assertEqual(referral.referrer_voucher.assigned_user, self.referrer)
        self.assertEqual(referral.referee_voucher.assigned_user, self.referee)

        # Stranger cannot use referrer's assigned voucher
        with self.assertRaises(VoucherError):
            validate_voucher(referral.referrer_voucher.code, user=self.stranger)

        # Calling reward again on a second paid order does NOT create duplicate vouchers
        voucher_count_before = Voucher.objects.count()
        order2 = Order.objects.create(
            order_code="LH20270110999",
            user=self.referee,
            status=Order.Status.PAID,
            subtotal_amount=Decimal("400000"),
            total_amount=Decimal("400000"),
        )
        self.assertIsNone(reward_referral_on_first_paid_order(order2))
        self.assertEqual(Voucher.objects.count(), voucher_count_before)

    def test_referral_blocks_self_referral_and_duplicate_abuse(self):
        ref_code = get_or_create_referral_code(self.referrer)

        # Self-referral blocked
        with self.assertRaises(ReferralError):
            register_referral(self.referrer, ref_code.code)

        # First valid registration
        register_referral(self.referee, ref_code.code)

        # Duplicate registration by same referee blocked
        stranger_code = get_or_create_referral_code(self.stranger)
        with self.assertRaises(ReferralError):
            register_referral(self.referee, stranger_code.code)

        # Circular referral blocked (referrer trying to use referee's code)
        referee_code = get_or_create_referral_code(self.referee)
        with self.assertRaises(ReferralError):
            register_referral(self.referrer, referee_code.code)


class CartServiceAndViewsTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(
            email="cart_a@gmail.com",
            password="StrongPassword123!",
        )
        self.user_b = User.objects.create_user(
            email="cart_b@gmail.com",
            password="StrongPassword123!",
        )
        self.instructor = User.objects.create_user(
            email="cart_gv@learnhub.vn",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="Data")
        self.published_course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="SQL Cơ Bản",
            price=Decimal("350000"),
            status=Course.Status.PUBLISHED,
        )
        self.draft_course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Khóa Nháp",
            price=Decimal("400000"),
            status=Course.Status.DRAFT,
        )

    def test_add_duplicate_unpublished_owned_and_ownership_isolation(self):
        # Unpublished course blocked
        with self.assertRaises(CartError):
            add_course_to_cart(self.user_a, self.draft_course)

        # Owned course blocked via enrollment checker hook
        with override_settings(
            LEARNHUB_ENROLLMENT_CHECKER=lambda u, cid: u.pk == self.user_a.pk
            and cid == self.published_course.pk
        ):
            with self.assertRaises(CartError):
                add_course_to_cart(self.user_a, self.published_course)

        # Add published course happy path + duplicate does not create 2nd row
        item1, created1 = add_course_to_cart(self.user_a, self.published_course)
        item2, created2 = add_course_to_cart(self.user_a, self.published_course)
        self.assertTrue(created1)
        self.assertFalse(created2)
        self.assertEqual(item1.pk, item2.pk)

        summary = get_cart_summary(self.user_a)
        self.assertEqual(summary["item_count"], 1)
        self.assertEqual(summary["pricing"].total_amount, Decimal("350000"))

        # User B cannot remove User A's cart item
        removed_by_b = remove_course_from_cart(self.user_b, self.published_course.pk)
        self.assertFalse(removed_by_b)
        self.assertEqual(CartItem.objects.filter(cart__user=self.user_a).count(), 1)

        # User A removes via view and total updates to 0
        self.client.force_login(self.user_a)
        res = self.client.post(
            reverse("orders:cart_remove", kwargs={"course_id": self.published_course.pk}),
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()["item_count"], 0)
        self.assertEqual(res.json()["total_amount"], 0)


class OrderCheckoutAndHistoryTests(TestCase):
    def setUp(self):
        self.user_a = User.objects.create_user(
            email="order_a@gmail.com",
            password="StrongPassword123!",
        )
        self.user_b = User.objects.create_user(
            email="order_b@gmail.com",
            password="StrongPassword123!",
        )
        self.instructor = User.objects.create_user(
            email="order_gv@learnhub.vn",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="Design")
        self.course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Figma Pro",
            price=Decimal("450000"),
            status=Course.Status.PUBLISHED,
        )

    def test_checkout_snapshot_order_code_expiry_and_history_isolation(self):
        add_course_to_cart(self.user_a, self.course)
        order = create_order_from_cart(self.user_a)

        # Alphanumeric order code LHYYYYMMDDNNN
        self.assertRegex(order.order_code, r"^LH\d{8}\d{3,}$")
        self.assertEqual(order.total_amount, Decimal("450000"))

        # Price change after order creation does not alter snapshot
        self.course.price = Decimal("999000")
        self.course.save(update_fields=["price"])
        item = order.items.get()
        self.assertEqual(item.unit_price_snapshot, Decimal("450000"))
        self.assertEqual(item.original_price_snapshot, Decimal("450000"))

        # User B cannot view User A's order detail
        self.client.force_login(self.user_b)
        res_other = self.client.get(
            reverse("orders:order_detail", kwargs={"order_code": order.order_code})
        )
        self.assertEqual(res_other.status_code, 404)

        # User B's history does not show User A's order
        res_b_hist = self.client.get(reverse("orders:order_history"))
        self.assertEqual(res_b_hist.status_code, 200)
        self.assertNotContains(res_b_hist, order.order_code)

        # Overdue order (> 30 min) auto-expires when viewing history
        Order.objects.filter(pk=order.pk).update(
            expires_at=timezone.now() - timedelta(minutes=1)
        )
        self.client.force_login(self.user_a)
        res_a_hist = self.client.get(reverse("orders:order_history"))
        self.assertEqual(res_a_hist.status_code, 200)
        self.assertContains(res_a_hist, order.order_code)
        order.refresh_from_db()
        self.assertEqual(order.status, Order.Status.EXPIRED)
        self.assertEqual(expire_overdue_orders(user=self.user_a), 0)


class GiftCodeTests(TestCase):
    def setUp(self):
        self.purchaser = User.objects.create_user(
            email="gifter@gmail.com",
            password="StrongPassword123!",
        )
        self.recipient = User.objects.create_user(
            email="friend@gmail.com",
            password="StrongPassword123!",
        )
        self.instructor = User.objects.create_user(
            email="gift_gv@learnhub.vn",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="Cloud")
        self.course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Docker & Kubernetes",
            price=Decimal("490000"),
            status=Course.Status.PUBLISHED,
        )

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_gift_code_lifecycle_single_use_and_no_enrollment_before_redeem(self):
        order_enrollments = []
        single_enrollments = []

        order, gift = create_gift_order(
            self.purchaser,
            self.course,
            self.recipient.email,
            note="Chúc bạn học tốt!",
        )
        self.assertEqual(gift.status, GiftCode.Status.PENDING_PAYMENT)

        # Unpaid gift code cannot be redeemed
        with self.assertRaises(GiftCodeError):
            redeem_gift_code(self.recipient, gift.code)

        # Pay gift order via wallet -> activates gift code + sends email,
        # but MUST NOT grant Enrollment to purchaser or recipient before redemption!
        Wallet.objects.create(user=self.purchaser, balance=Decimal("1000000"))
        with override_settings(
            LEARNHUB_ENROLLMENT_GRANTER=lambda o: order_enrollments.append(o.order_code) or 1,
            LEARNHUB_SINGLE_ENROLLMENT_GRANTER=lambda u, cid: single_enrollments.append((u.pk, cid)) or True,
        ):
            with self.captureOnCommitCallbacks(execute=True):
                pay_order_with_wallet(self.purchaser, order)

            gift.refresh_from_db()
            self.assertEqual(gift.status, GiftCode.Status.ACTIVE)
            self.assertIsNotNone(gift.email_sent_at)
            # Email sent to recipient with gift code
            self.assertEqual(len(mail.outbox), 1)
            self.assertEqual(mail.outbox[0].to, [self.recipient.email])
            self.assertIn(gift.code, mail.outbox[0].body)
            # Unredeemed gift code has granted ZERO enrollments
            self.assertEqual(order_enrollments, [])
            self.assertEqual(single_enrollments, [])

            # Recipient redeems gift code -> grants Enrollment exactly once
            redeemed = redeem_gift_code(self.recipient, gift.code)
            self.assertEqual(redeemed.status, GiftCode.Status.REDEEMED)
            self.assertEqual(redeemed.recipient_user, self.recipient)
            self.assertEqual(single_enrollments, [(self.recipient.pk, self.course.pk)])

            # Re-using the same gift code a 2nd time MUST fail
            with self.assertRaises(GiftCodeError):
                redeem_gift_code(self.purchaser, gift.code)
            self.assertEqual(len(single_enrollments), 1)
