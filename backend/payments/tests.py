from decimal import Decimal
from io import BytesIO
import json

from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.core.management import CommandError, call_command
from django.db import IntegrityError, transaction
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from openpyxl import load_workbook

from orders.models import Order
from payments.models import (
    Payment,
    PaymentReconciliationLog,
    Wallet,
    WalletTopUp,
    WalletTransaction,
)
from payments.services.reconciliation_service import (
    approve_reconciliation,
    reject_reconciliation,
)
from payments.services.wallet_service import (
    InsufficientWalletBalanceError,
    WalletError,
    create_topup_request,
    pay_order_with_wallet,
    refund_to_wallet,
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


class ReconciliationAndWebhookSimulatorTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="student@example.com",
            password="StrongPassword123!",
        )
        self.admin = User.objects.create_superuser(
            email="admin@learnhub.vn",
            password="AdminPassword123!",
        )
        self.order = Order.objects.create(
            order_code="LH20270105001",
            user=self.user,
            subtotal_amount=Decimal("500000"),
            total_amount=Decimal("500000"),
        )

    @override_settings(SEPAY_WEBHOOK_API_KEY="test-sepay-secret")
    def test_webhook_rejects_invalid_api_key(self):
        res = self.client.post(
            reverse("payments:sepay_webhook"),
            data=json.dumps({"id": "TX1", "transferType": "in", "transferAmount": 500000}),
            content_type="application/json",
            HTTP_AUTHORIZATION="Apikey wrong-key",
        )
        self.assertEqual(res.status_code, 401)

    def test_underpayment_overpayment_and_wrong_content_flag_reconciliation(self):
        # 1) Underpayment
        res_under = process_sepay_webhook(
            {
                "id": "TX-UNDER-1",
                "transferType": "in",
                "code": self.order.order_code,
                "content": f"{self.order.order_code} ck thieu",
                "transferAmount": 400000,
            }
        )
        self.assertEqual(res_under["status"], "needs_reconciliation")
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, Order.Status.NEEDS_RECONCILIATION)
        self.assertEqual(res_under["payment"].reconciliation_logs.count(), 1)

        # 2) Overpayment on a fresh order
        order2 = Order.objects.create(
            order_code="LH20270105002",
            user=self.user,
            subtotal_amount=Decimal("300000"),
            total_amount=Decimal("300000"),
        )
        res_over = process_sepay_webhook(
            {
                "id": "TX-OVER-2",
                "transferType": "in",
                "code": order2.order_code,
                "content": f"{order2.order_code} ck thua",
                "transferAmount": 350000,
            }
        )
        self.assertEqual(res_over["status"], "needs_reconciliation")
        order2.refresh_from_db()
        self.assertEqual(order2.status, Order.Status.NEEDS_RECONCILIATION)

        # 3) Wrong transfer content (no matching order)
        res_wrong = process_sepay_webhook(
            {
                "id": "TX-WRONG-3",
                "transferType": "in",
                "code": "",
                "content": "chuyen tien hoc phi",
                "transferAmount": 500000,
            }
        )
        self.assertEqual(res_wrong["status"], "needs_reconciliation")
        self.assertIsNone(res_wrong["payment"].order)

    def test_admin_can_approve_and_reject_reconciliation_and_non_admin_is_blocked(self):
        flagged = process_sepay_webhook(
            {
                "id": "TX-RECON-1",
                "transferType": "in",
                "code": self.order.order_code,
                "transferAmount": 450000,
            }
        )["payment"]

        # Non-admin blocked in service & view
        with self.assertRaises(PermissionDenied):
            approve_reconciliation(flagged, self.user, note="Self approve attempt")

        self.client.force_login(self.user)
        res_forbidden = self.client.get(reverse("payments:reconciliation_list"))
        self.assertEqual(res_forbidden.status_code, 403)

        # Admin approves -> Order=paid, Payment=succeeded, log created, order_paid fired
        fired = []

        def _listener(sender, order=None, payment=None, **kwargs):
            fired.append(order.order_code)

        order_paid.connect(_listener)
        try:
            with self.captureOnCommitCallbacks(execute=True):
                approve_reconciliation(flagged, self.admin, note="Đã đối chiếu sao kê")
        finally:
            order_paid.disconnect(_listener)

        flagged.refresh_from_db()
        self.order.refresh_from_db()
        self.assertEqual(flagged.status, Payment.Status.SUCCEEDED)
        self.assertEqual(self.order.status, Order.Status.PAID)
        self.assertEqual(fired, [self.order.order_code])
        self.assertTrue(
            flagged.reconciliation_logs.filter(
                action=PaymentReconciliationLog.Action.APPROVED,
                actor=self.admin,
            ).exists()
        )

        # Admin rejects another flagged payment
        order2 = Order.objects.create(
            order_code="LH20270105003",
            user=self.user,
            subtotal_amount=Decimal("200000"),
            total_amount=Decimal("200000"),
        )
        flagged2 = process_sepay_webhook(
            {
                "id": "TX-RECON-2",
                "transferType": "in",
                "code": order2.order_code,
                "transferAmount": 10000,
            }
        )["payment"]
        reject_reconciliation(flagged2, self.admin, note="Giao dịch sai số tiền")
        flagged2.refresh_from_db()
        order2.refresh_from_db()
        self.assertEqual(flagged2.status, Payment.Status.FAILED)
        self.assertEqual(order2.status, Order.Status.CANCELLED)

    @override_settings(DEBUG=False)
    def test_simulator_is_blocked_when_debug_is_false(self):
        self.client.force_login(self.admin)
        res = self.client.post(
            reverse("payments:simulate_sepay_webhook"),
            {"code": self.order.order_code, "amount": "500000"},
        )
        self.assertEqual(res.status_code, 404)

        with self.assertRaises(CommandError):
            call_command(
                "simulate_sepay_webhook",
                code=self.order.order_code,
                amount=500000,
            )

    @override_settings(DEBUG=True)
    def test_simulator_runs_same_webhook_service_when_debug_is_true(self):
        self.client.force_login(self.user)
        res = self.client.post(
            reverse("payments:simulate_sepay_webhook"),
            {
                "code": self.order.order_code,
                "amount": "500000",
                "tx_id": "SIM-DEMO-001",
            },
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(res.status_code, 200)
        self.order.refresh_from_db()
        self.assertEqual(self.order.status, Order.Status.PAID)

        # Replaying same tx_id is deduplicated
        res_dup = self.client.post(
            reverse("payments:simulate_sepay_webhook"),
            {
                "code": self.order.order_code,
                "amount": "500000",
                "tx_id": "SIM-DEMO-001",
            },
            HTTP_ACCEPT="application/json",
        )
        self.assertEqual(res_dup.status_code, 200)
        self.assertEqual(res_dup.json()["status"], "duplicate")


class WalletAndRefundContractTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="walletuser@example.com",
            password="StrongPassword123!",
        )
        self.other_user = User.objects.create_user(
            email="other@example.com",
            password="StrongPassword123!",
        )
        self.order = Order.objects.create(
            order_code="LH20270108001",
            user=self.user,
            subtotal_amount=Decimal("250000"),
            total_amount=Decimal("250000"),
        )

    def test_wallet_topup_webhook_credits_once_and_deduplicates(self):
        topup = create_topup_request(self.user, Decimal("300000"))
        self.assertTrue(topup.topup_code.startswith("NAP"))

        payload = {
            "id": "SEPAY-NAP-001",
            "transferType": "in",
            "code": topup.topup_code,
            "content": f"{topup.topup_code} nap vi",
            "transferAmount": 300000,
        }
        res1 = process_sepay_webhook(payload)
        self.assertEqual(res1["status"], "succeeded")

        wallet = Wallet.objects.get(user=self.user)
        self.assertEqual(wallet.balance, Decimal("300000"))
        self.assertEqual(
            WalletTransaction.objects.filter(
                wallet=wallet,
                transaction_type=WalletTransaction.TransactionType.TOPUP,
            ).count(),
            1,
        )

        # Replay webhook -> must NOT credit twice
        res2 = process_sepay_webhook(payload)
        self.assertEqual(res2["status"], "duplicate")
        wallet.refresh_from_db()
        self.assertEqual(wallet.balance, Decimal("300000"))

    def test_wallet_payment_prevents_negative_balance_and_enforces_ownership(self):
        wallet = Wallet.objects.create(user=self.user, balance=Decimal("100000"))

        # Insufficient balance -> blocked, balance stays 100,000 (never negative)
        with self.assertRaises(InsufficientWalletBalanceError):
            pay_order_with_wallet(self.user, self.order)

        wallet.refresh_from_db()
        self.order.refresh_from_db()
        self.assertEqual(wallet.balance, Decimal("100000"))
        self.assertEqual(self.order.status, Order.Status.PENDING)

        # Other user cannot pay user's order
        Wallet.objects.create(user=self.other_user, balance=Decimal("500000"))
        with self.assertRaises(PermissionDenied):
            pay_order_with_wallet(self.other_user, self.order)

        # Top up to sufficient balance and pay
        wallet.balance = Decimal("300000")
        wallet.save(update_fields=["balance"])

        fired = []

        def _listener(sender, order=None, payment=None, **kwargs):
            fired.append(order.order_code)

        order_paid.connect(_listener)
        try:
            with self.captureOnCommitCallbacks(execute=True):
                payment = pay_order_with_wallet(self.user, self.order)
        finally:
            order_paid.disconnect(_listener)

        wallet.refresh_from_db()
        self.order.refresh_from_db()
        self.assertEqual(wallet.balance, Decimal("50000"))
        self.assertEqual(self.order.status, Order.Status.PAID)
        self.assertEqual(payment.status, Payment.Status.SUCCEEDED)
        self.assertEqual(fired, [self.order.order_code])

    def test_refund_to_wallet_is_idempotent_and_rejects_unpaid_order(self):
        # Unpaid order cannot be refunded
        with self.assertRaises(WalletError):
            refund_to_wallet(self.order)

        # Pay order first
        wallet = Wallet.objects.create(user=self.user, balance=Decimal("300000"))
        pay_order_with_wallet(self.user, self.order)
        wallet.refresh_from_db()
        self.assertEqual(wallet.balance, Decimal("50000"))

        # Refund 1st time -> balance restored to 300,000
        tx1 = refund_to_wallet(self.order, note="Học viên yêu cầu hoàn tiền trong 7 ngày")
        wallet.refresh_from_db()
        self.order.refresh_from_db()
        self.assertIsNotNone(tx1)
        self.assertEqual(wallet.balance, Decimal("300000"))
        self.assertEqual(self.order.status, Order.Status.REFUNDED)
        self.assertEqual(tx1.idempotency_key, f"refund:order:{self.order.pk}")

        # Refund 2nd time -> idempotent, balance MUST NOT increase again!
        tx2 = refund_to_wallet(self.order, note="Gọi lặp lần 2")
        wallet.refresh_from_db()
        self.assertEqual(tx2.pk, tx1.pk)
        self.assertEqual(wallet.balance, Decimal("300000"))
        self.assertEqual(
            WalletTransaction.objects.filter(
                idempotency_key=f"refund:order:{self.order.pk}"
            ).count(),
            1,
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

    def test_vietqr_payment_page_and_status_polling_enforce_ownership(self):
        # Other user gets 404 on payment page & status endpoint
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

        # Owner opens payment page -> sees QR URL, order_code, exact amount & pending Payment created
        self.client.force_login(self.user)
        res = self.client.get(
            reverse("payments:order_payment", kwargs={"order_code": self.order.order_code})
        )
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "qr.sepay.vn/img")
        self.assertContains(res, self.order.order_code)
        self.assertContains(res, "420000")
        self.assertTrue(
            Payment.objects.filter(
                order=self.order,
                provider=Payment.Provider.SEPAY,
                status=Payment.Status.PENDING,
            ).exists()
        )

        # Status polling returns pending JSON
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
                    # Replay same webhook -> must be deduplicated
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
        # Both enrollment granter and order_paid fired EXACTLY ONCE
        self.assertEqual(granted_orders, [self.order.order_code])
        self.assertEqual(fired_signals, [self.order.order_code])


class InvoiceExcelRevenueTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            email="invoice_owner@gmail.com",
            password="StrongPassword123!",
        )
        self.other = User.objects.create_user(
            email="invoice_other@gmail.com",
            password="StrongPassword123!",
        )
        self.admin = User.objects.create_superuser(
            email="invoice_admin@learnhub.vn",
            password="AdminPassword123!",
        )
        self.pending_order = Order.objects.create(
            order_code="LH20270112001",
            user=self.owner,
            status=Order.Status.PENDING,
            subtotal_amount=Decimal("500000"),
            total_amount=Decimal("500000"),
        )
        self.paid_order = Order.objects.create(
            order_code="LH20270112002",
            user=self.owner,
            status=Order.Status.PAID,
            subtotal_amount=Decimal("500000"),
            voucher_discount_amount=Decimal("50000"),
            total_amount=Decimal("450000"),
            paid_at=timezone.now(),
        )
        self.refunded_order = Order.objects.create(
            order_code="LH20270112003",
            user=self.owner,
            status=Order.Status.PAID,
            subtotal_amount=Decimal("200000"),
            total_amount=Decimal("200000"),
            paid_at=timezone.now(),
        )
        self.sepay_payment = Payment.objects.create(
            order=self.paid_order,
            provider=Payment.Provider.SEPAY,
            method=Payment.Method.BANK_TRANSFER_QR,
            status=Payment.Status.SUCCEEDED,
            amount=Decimal("450000"),
            received_amount=Decimal("450000"),
            provider_transaction_id="SEPAY-RPT-1",
            paid_at=timezone.now(),
        )
        self.wallet_payment = Payment.objects.create(
            order=self.refunded_order,
            provider=Payment.Provider.WALLET,
            method=Payment.Method.WALLET,
            status=Payment.Status.SUCCEEDED,
            amount=Decimal("200000"),
            received_amount=Decimal("200000"),
            paid_at=timezone.now(),
        )

    def test_invoice_pdf_permissions_and_paid_only_guard(self):
        url_paid = reverse("payments:order_invoice_pdf", kwargs={"order_code": self.paid_order.order_code})
        url_pending = reverse("payments:order_invoice_pdf", kwargs={"order_code": self.pending_order.order_code})

        # Other user -> 403
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(url_paid).status_code, 403)

        # Owner on unpaid order -> 400
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(url_pending).status_code, 400)

        # Owner on paid order -> 200 valid PDF
        res_owner = self.client.get(url_paid)
        self.assertEqual(res_owner.status_code, 200)
        self.assertEqual(res_owner["Content-Type"], "application/pdf")
        self.assertTrue(res_owner.content.startswith(b"%PDF-"))

        # Admin on paid order -> 200 valid PDF
        self.client.force_login(self.admin)
        res_admin = self.client.get(url_paid)
        self.assertEqual(res_admin.status_code, 200)
        self.assertTrue(res_admin.content.startswith(b"%PDF-"))

    def test_admin_transactions_excel_export_matches_filters_and_blocks_non_admin(self):
        tx_url = reverse("payments:admin_transactions")
        export_url = reverse("payments:admin_transactions_export")

        # Non-admin blocked 403
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(tx_url).status_code, 403)
        self.assertEqual(self.client.get(export_url).status_code, 403)

        # Admin exports filtered wallet transactions
        self.client.force_login(self.admin)
        res_page = self.client.get(f"{tx_url}?status=succeeded&method=wallet")
        self.assertEqual(res_page.status_code, 200)
        self.assertContains(res_page, self.refunded_order.order_code)
        self.assertNotContains(res_page, self.paid_order.order_code)

        res_xlsx = self.client.get(f"{export_url}?status=succeeded&method=wallet")
        self.assertEqual(res_xlsx.status_code, 200)
        self.assertIn("spreadsheetml.sheet", res_xlsx["Content-Type"])

        wb = load_workbook(BytesIO(res_xlsx.content))
        ws = wb.active
        rows = list(ws.iter_rows(values_only=True))
        # 1 header row + 1 matching wallet payment row
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1][1], self.refunded_order.order_code)
        self.assertEqual(rows[1][6], 200000)

    def test_admin_revenue_chart_subtracts_refunded_orders_and_blocks_non_admin(self):
        dash_url = reverse("payments:admin_revenue_dashboard")
        data_url = reverse("payments:admin_revenue_data")

        # Non-admin blocked 403
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(dash_url).status_code, 403)
        self.assertEqual(self.client.get(data_url).status_code, 403)

        # Refund self.refunded_order via refund_to_wallet -> net revenue must drop from 650k to 450k
        refund_to_wallet(self.refunded_order)

        self.client.force_login(self.admin)
        for period in ("day", "week", "month"):
            res = self.client.get(f"{data_url}?period={period}")
            self.assertEqual(res.status_code, 200)
            payload = res.json()
            self.assertEqual(payload["period"], period)
            self.assertEqual(payload["totals"]["gross_revenue"], 650000)
            self.assertEqual(payload["totals"]["refunded_amount"], 200000)
            self.assertEqual(payload["totals"]["net_revenue"], 450000)
            self.assertEqual(sum(payload["net_revenue"]), 450000)

