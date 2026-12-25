from decimal import Decimal

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase

from orders.models import Order
from payments.models import (
    Payment,
    PaymentReconciliationLog,
    Wallet,
    WalletTopUp,
    WalletTransaction,
)

User = get_user_model()


class PaymentModelsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="learner@example.com",
            password="StrongPassword123!",
        )
        self.admin = User.objects.create_superuser(
            email="admin@example.com",
            password="AdminPassword123!",
        )
        self.order = Order.objects.create(
            order_code="LH20261223002",
            user=self.user,
            subtotal_amount=Decimal("300000"),
            total_amount=Decimal("300000"),
        )

    def test_payment_provider_transaction_id_is_unique_for_idempotency(self):
        Payment.objects.create(
            order=self.order,
            amount=Decimal("300000"),
            transfer_content=self.order.order_code,
            provider_transaction_id="SEPAY-92704",
            raw_response={"id": 92704, "transferAmount": 300000},
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Payment.objects.create(
                    order=self.order,
                    amount=Decimal("300000"),
                    transfer_content=self.order.order_code,
                    provider_transaction_id="SEPAY-92704",
                )

    def test_payment_allows_multiple_pending_rows_with_null_transaction_id(self):
        p1 = Payment.objects.create(order=self.order, amount=Decimal("300000"))
        p2 = Payment.objects.create(order=self.order, amount=Decimal("300000"))
        self.assertIsNone(p1.provider_transaction_id)
        self.assertIsNone(p2.provider_transaction_id)

    def test_reconciliation_log_records_admin_action(self):
        payment = Payment.objects.create(
            order=self.order,
            amount=Decimal("300000"),
            received_amount=Decimal("250000"),
            status=Payment.Status.NEEDS_RECONCILIATION,
        )
        log = PaymentReconciliationLog.objects.create(
            payment=payment,
            actor=self.admin,
            action=PaymentReconciliationLog.Action.REJECTED,
            previous_status=Payment.Status.NEEDS_RECONCILIATION,
            new_status=Payment.Status.FAILED,
            note="Chuyển thiếu 50.000đ",
        )
        self.assertEqual(log.actor, self.admin)
        self.assertEqual(payment.reconciliation_logs.count(), 1)

    def test_wallet_balance_cannot_be_negative(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Wallet.objects.create(user=self.user, balance=Decimal("-1"))

    def test_wallet_topup_and_transaction_idempotency(self):
        wallet = Wallet.objects.create(user=self.user, balance=Decimal("100000"))
        topup = WalletTopUp.objects.create(
            wallet=wallet,
            topup_code="NAP20261223001",
            amount=Decimal("100000"),
            status=WalletTopUp.Status.SUCCEEDED,
            provider_transaction_id="SEPAY-TOPUP-1",
        )
        self.assertEqual(topup.amount, Decimal("100000"))

        WalletTransaction.objects.create(
            wallet=wallet,
            transaction_type=WalletTransaction.TransactionType.TOPUP,
            amount=Decimal("100000"),
            balance_before=Decimal("0"),
            balance_after=Decimal("100000"),
            reference_code=topup.topup_code,
            idempotency_key="topup:SEPAY-TOPUP-1",
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                WalletTransaction.objects.create(
                    wallet=wallet,
                    transaction_type=WalletTransaction.TransactionType.TOPUP,
                    amount=Decimal("100000"),
                    balance_before=Decimal("100000"),
                    balance_after=Decimal("200000"),
                    reference_code=topup.topup_code,
                    idempotency_key="topup:SEPAY-TOPUP-1",
                )
