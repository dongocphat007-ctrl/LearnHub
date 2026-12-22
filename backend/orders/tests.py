from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.utils import timezone

from orders.models import Cart, CartItem, Order, OrderItem, Voucher

User = get_user_model()


class OrderModelsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="student@example.edu.vn",
            password="StrongPassword123!",
        )

    def test_cart_item_prevents_duplicate_course(self):
        cart = Cart.objects.create(user=self.user)
        CartItem.objects.create(cart=cart, course_id=101)

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                CartItem.objects.create(cart=cart, course_id=101)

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
            course_id=101,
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
