from decimal import Decimal
import json

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.urls import reverse

from orders.models import Order
from payments.models import (
    Payment,
    PaymentReconciliationLog,
    Wallet,
    WalletTopUp,
    WalletTransaction,
)
from payments.services.webhook_service import process_sepay_webhook
from payments.signals import order_paid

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


class VietQRAndSePayWebhookTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="qr_buyer@gmail.com",
            password="StrongPassword123!",
        )
        self.other_user = User.objects.create_user(
            email="qr_other@gmail.com",
            password="StrongPassword123!",
        )
        self.order = Order.objects.create(
            order_code="LH20270102001",
            user=self.user,
            subtotal_amount=Decimal("420000"),
            total_amount=Decimal("420000"),
        )

    @override_settings(SEPAY_WEBHOOK_API_KEY="sepay-week2-secret")
    def test_webhook_rejects_invalid_api_key(self):
        res = self.client.post(
            reverse("payments:sepay_webhook"),
            data=json.dumps({"id": "TX1", "transferType": "in", "transferAmount": 420000}),
            content_type="application/json",
            HTTP_AUTHORIZATION="Apikey wrong-key",
        )
        self.assertEqual(res.status_code, 401)

    def test_vietqr_payment_page_and_status_polling_enforce_ownership(self):
        self.client.force_login(self.other_user)
        self.assertEqual(
            self.client.get(
                reverse("payments:order_payment", kwargs={"order_code": self.order.order_code})
            ).status_code,
            404,
        )
        self.assertEqual(
            self.client.get(
                reverse("payments:order_payment_status", kwargs={"order_code": self.order.order_code})
            ).status_code,
            404,
        )

        self.client.force_login(self.user)
        res = self.client.get(
            reverse("payments:order_payment", kwargs={"order_code": self.order.order_code})
        )
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "qr.sepay.vn/img")
        self.assertContains(res, self.order.order_code)
        self.assertContains(res, "420000")

        status_res = self.client.get(
            reverse("payments:order_payment_status", kwargs={"order_code": self.order.order_code})
        )
        self.assertEqual(status_res.status_code, 200)
        self.assertEqual(status_res.json()["status"], Order.Status.PENDING)
        self.assertFalse(status_res.json()["is_paid"])

    @override_settings(SEPAY_WEBHOOK_API_KEY="sepay-week2-secret")
    def test_real_sepay_webhook_marks_paid_grants_enrollment_and_deduplicates_replay(self):
        granted_orders = []
        fired_signals = []

        def _listener(sender, order=None, payment=None, **kwargs):
            fired_signals.append(order.order_code)

        payload = {
            "id": "SEPAY-W2-90001",
            "gateway": "MBBank",
            "transferType": "in",
            "code": self.order.order_code,
            "content": f"{self.order.order_code} thanh toan",
            "transferAmount": 420000,
        }

        order_paid.connect(_listener)
        try:
            with override_settings(
                LEARNHUB_ENROLLMENT_GRANTER=lambda o: granted_orders.append(o.order_code) or 1
            ):
                with self.captureOnCommitCallbacks(execute=True):
                    res1 = self.client.post(
                        reverse("payments:sepay_webhook"),
                        data=json.dumps(payload),
                        content_type="application/json",
                        HTTP_AUTHORIZATION="Apikey sepay-week2-secret",
                    )
                    res2 = self.client.post(
                        reverse("payments:sepay_webhook"),
                        data=json.dumps(payload),
                        content_type="application/json",
                        HTTP_AUTHORIZATION="Apikey sepay-week2-secret",
                    )
        finally:
            order_paid.disconnect(_listener)

        self.assertEqual(res1.status_code, 200)
        self.assertEqual(res1.json()["status"], "succeeded")
        self.assertEqual(res2.status_code, 200)
        self.assertEqual(res2.json()["status"], "duplicate")

        self.order.refresh_from_db()
        self.assertEqual(self.order.status, Order.Status.PAID)
        payment = Payment.objects.get(provider_transaction_id="SEPAY-W2-90001")
        self.assertEqual(payment.status, Payment.Status.SUCCEEDED)
        self.assertEqual(payment.raw_response.get("id"), "SEPAY-W2-90001")
        self.assertEqual(granted_orders, [self.order.order_code])
        self.assertEqual(fired_signals, [self.order.order_code])

    def test_mismatched_amount_flags_needs_reconciliation(self):
        res = process_sepay_webhook(
            {
                "id": "SEPAY-W2-SHORT-1",
                "transferType": "in",
                "code": self.order.order_code,
                "transferAmount": 100000,
            }
        )
        self.assertEqual(res["status"], "needs_reconciliation")
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, Order.Status.NEEDS_RECONCILIATION)
