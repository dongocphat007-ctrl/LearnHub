from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from courses.models import Category, Course
from orders.models import Cart, CartItem, Order, OrderItem, Voucher
from orders.services.cart_service import (
    CartError,
    add_course_to_cart,
    get_cart_summary,
    remove_course_from_cart,
)
from orders.services.order_service import create_order_from_cart, expire_overdue_orders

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
        with self.assertRaises(CartError):
            add_course_to_cart(self.user_a, self.draft_course)

        with override_settings(
            LEARNHUB_ENROLLMENT_CHECKER=lambda u, cid: u.pk == self.user_a.pk
            and cid == self.published_course.pk
        ):
            with self.assertRaises(CartError):
                add_course_to_cart(self.user_a, self.published_course)

        item1, created1 = add_course_to_cart(self.user_a, self.published_course)
        item2, created2 = add_course_to_cart(self.user_a, self.published_course)
        self.assertTrue(created1)
        self.assertFalse(created2)
        self.assertEqual(item1.pk, item2.pk)

        summary = get_cart_summary(self.user_a)
        self.assertEqual(summary["item_count"], 1)
        self.assertEqual(summary["total_amount"], Decimal("350000"))

        removed_by_b = remove_course_from_cart(self.user_b, self.published_course.pk)
        self.assertFalse(removed_by_b)
        self.assertEqual(CartItem.objects.filter(cart__user=self.user_a).count(), 1)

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

        self.assertRegex(order.order_code, r"^LH\d{8}\d{3,}$")
        self.assertEqual(order.total_amount, Decimal("450000"))

        self.course.price = Decimal("999000")
        self.course.save(update_fields=["price"])
        item = order.items.get()
        self.assertEqual(item.unit_price_snapshot, Decimal("450000"))
        self.assertEqual(item.original_price_snapshot, Decimal("450000"))

        self.client.force_login(self.user_b)
        res_other = self.client.get(
            reverse("orders:order_detail", kwargs={"order_code": order.order_code})
        )
        self.assertEqual(res_other.status_code, 404)

        res_b_hist = self.client.get(reverse("orders:order_history"))
        self.assertEqual(res_b_hist.status_code, 200)
        self.assertNotContains(res_b_hist, order.order_code)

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
