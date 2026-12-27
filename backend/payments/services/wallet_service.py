from decimal import Decimal
import os
import secrets
from typing import Optional
from urllib.parse import urlencode

from django.conf import settings
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.utils import timezone

from orders.models import Order
from payments.models import (
    Payment,
    PaymentReconciliationLog,
    Wallet,
    WalletTopUp,
    WalletTransaction,
)
from payments.signals import order_paid


class WalletError(ValidationError):
    """Domain validation error for wallet operations."""


class InsufficientWalletBalanceError(WalletError):
    """Raised when wallet balance is insufficient to pay for an order."""


def build_vietqr_url(amount: Decimal, transfer_content: str) -> str:
    bank_name = getattr(settings, "SEPAY_BANK_NAME", None) or os.getenv("SEPAY_BANK_NAME", "MBBank")
    account_number = getattr(settings, "SEPAY_ACCOUNT_NUMBER", None) or os.getenv(
        "SEPAY_ACCOUNT_NUMBER", "0000000000"
    )
    query = urlencode(
        {
            "bank": bank_name,
            "acc": account_number,
            "template": "compact",
            "amount": str(int(Decimal(amount))),
            "des": transfer_content,
        }
    )
    return f"https://qr.sepay.vn/img?{query}"


def get_or_create_wallet(user) -> Wallet:
    wallet, _ = Wallet.objects.get_or_create(user=user)
    return wallet


def generate_topup_code(now=None) -> str:
    """Generate unique alphanumeric top-up code starting with NAP (REQ-PAY-05)."""
    dt = timezone.localtime(now or timezone.now())
    prefix = f"NAP{dt.strftime('%Y%m%d')}"
    for _ in range(30):
        suffix = secrets.token_hex(3).upper()
        candidate = f"{prefix}{suffix}"
        if not WalletTopUp.objects.filter(topup_code=candidate).exists():
            return candidate
    raise WalletError("Không thể sinh mã nạp ví, vui lòng thử lại.")


def create_topup_request(user, amount: Decimal) -> WalletTopUp:
    """REQ-PAY-05: Create a pending WalletTopUp with unique NAP... code."""
    amount = Decimal(amount)
    if amount <= 0:
        raise WalletError("Số tiền nạp ví phải lớn hơn 0.")
    wallet = get_or_create_wallet(user)
    return WalletTopUp.objects.create(
        wallet=wallet,
        topup_code=generate_topup_code(),
        amount=amount,
        status=WalletTopUp.Status.PENDING,
    )


def process_topup_webhook(payload: dict, topup_code: str, provider_transaction_id: str) -> dict:
    """
    REQ-PAY-05: Credit wallet exactly once when SePay webhook matches NAP... code and amount.
    Runs inside transaction.atomic() with select_for_update() and idempotency key.
    """
    received_amount = Decimal(str(payload.get("transferAmount", "0")))
    idempotency_key = f"topup:{provider_transaction_id}"

    with transaction.atomic():
        if (
            WalletTopUp.objects.filter(provider_transaction_id=provider_transaction_id).exists()
            or WalletTransaction.objects.filter(idempotency_key=idempotency_key).exists()
        ):
            return {
                "status": "duplicate",
                "provider_transaction_id": provider_transaction_id,
            }

        topup = (
            WalletTopUp.objects.select_for_update()
            .select_related("wallet")
            .filter(topup_code__iexact=topup_code)
            .first()
        )
        if topup is None:
            payment = Payment.objects.create(
                order=None,
                provider=Payment.Provider.SEPAY,
                method=Payment.Method.BANK_TRANSFER_QR,
                status=Payment.Status.NEEDS_RECONCILIATION,
                amount=Decimal("0"),
                received_amount=received_amount,
                transfer_content=topup_code[:64],
                provider_transaction_id=provider_transaction_id,
                raw_response=payload,
            )
            PaymentReconciliationLog.objects.create(
                payment=payment,
                actor=None,
                action=PaymentReconciliationLog.Action.FLAGGED,
                previous_status="none",
                new_status=Payment.Status.NEEDS_RECONCILIATION,
                note=f"Sai nội dung nạp ví: không tìm thấy mã nạp {topup_code}.",
            )
            return {
                "status": "needs_reconciliation",
                "payment": payment,
                "reason": f"Không tìm thấy mã nạp {topup_code}.",
            }

        if topup.status != WalletTopUp.Status.PENDING:
            return {
                "status": "ignored",
                "topup": topup,
                "reason": f"Lệnh nạp {topup.topup_code} đã ở trạng thái {topup.status}.",
            }

        if received_amount != topup.amount:
            topup.status = WalletTopUp.Status.NEEDS_RECONCILIATION
            topup.provider_transaction_id = provider_transaction_id
            topup.raw_response = payload
            topup.save(update_fields=["status", "provider_transaction_id", "raw_response"])

            diff_label = "chuyển thiếu" if received_amount < topup.amount else "chuyển thừa"
            reason = (
                f"Lệnh nạp ví {topup.topup_code} {diff_label}: "
                f"cần {topup.amount} VND, thực nhận {received_amount} VND."
            )
            payment = Payment.objects.create(
                order=None,
                provider=Payment.Provider.SEPAY,
                method=Payment.Method.BANK_TRANSFER_QR,
                status=Payment.Status.NEEDS_RECONCILIATION,
                amount=topup.amount,
                received_amount=received_amount,
                transfer_content=topup.topup_code[:64],
                raw_response=payload,
            )
            PaymentReconciliationLog.objects.create(
                payment=payment,
                actor=None,
                action=PaymentReconciliationLog.Action.FLAGGED,
                previous_status=WalletTopUp.Status.PENDING,
                new_status=Payment.Status.NEEDS_RECONCILIATION,
                note=reason,
            )
            return {
                "status": "needs_reconciliation",
                "topup": topup,
                "payment": payment,
                "reason": reason,
            }

        now = timezone.now()
        wallet = Wallet.objects.select_for_update().get(pk=topup.wallet_id)
        balance_before = Decimal(wallet.balance)
        balance_after = balance_before + received_amount
        wallet.balance = balance_after
        wallet.save(update_fields=["balance", "updated_at"])

        topup.status = WalletTopUp.Status.SUCCEEDED
        topup.provider_transaction_id = provider_transaction_id
        topup.raw_response = payload
        topup.completed_at = now
        topup.save(
            update_fields=[
                "status",
                "provider_transaction_id",
                "raw_response",
                "completed_at",
            ]
        )

        tx = WalletTransaction.objects.create(
            wallet=wallet,
            transaction_type=WalletTransaction.TransactionType.TOPUP,
            amount=received_amount,
            balance_before=balance_before,
            balance_after=balance_after,
            reference_code=topup.topup_code,
            idempotency_key=idempotency_key,
            note=f"Nạp tiền vào ví LearnHub ({topup.topup_code})",
        )
        return {
            "status": "succeeded",
            "topup": topup,
            "wallet_transaction": tx,
        }


def pay_order_with_wallet(user, order: Order) -> Payment:
    """
    REQ-PAY-06: Pay a pending Order using Wallet balance inside transaction.atomic()
    with select_for_update(). Never allows negative balance; completes Order and
    dispatches `order_paid` signal in on_commit.
    """
    now = timezone.now()
    idempotency_key = f"payment:order:{order.pk}"

    with transaction.atomic():
        locked_order = Order.objects.select_for_update().get(pk=order.pk)
        if locked_order.user_id != user.pk:
            raise PermissionDenied("Bạn không có quyền thanh toán đơn hàng này.")

        existing_tx = (
            WalletTransaction.objects.select_related("payment")
            .filter(idempotency_key=idempotency_key)
            .first()
        )
        if existing_tx is not None and existing_tx.payment is not None:
            return existing_tx.payment

        if locked_order.status != Order.Status.PENDING:
            raise WalletError(
                f"Đơn hàng {locked_order.order_code} không ở trạng thái chờ thanh toán."
            )
        if locked_order.expires_at and locked_order.expires_at < now:
            locked_order.status = Order.Status.EXPIRED
            locked_order.save(update_fields=["status", "updated_at"])
            raise WalletError(f"Đơn hàng {locked_order.order_code} đã hết hạn thanh toán.")

        wallet = get_or_create_wallet(user)
        wallet = Wallet.objects.select_for_update().get(pk=wallet.pk)

        total_amount = Decimal(locked_order.total_amount)
        balance_before = Decimal(wallet.balance)
        if balance_before < total_amount:
            raise InsufficientWalletBalanceError(
                "Số dư ví không đủ để thanh toán đơn hàng này."
            )

        balance_after = balance_before - total_amount
        if balance_after < 0:
            raise InsufficientWalletBalanceError("Số dư ví không được phép âm.")

        wallet.balance = balance_after
        wallet.save(update_fields=["balance", "updated_at"])

        payment = Payment.objects.create(
            order=locked_order,
            provider=Payment.Provider.WALLET,
            method=Payment.Method.WALLET,
            status=Payment.Status.SUCCEEDED,
            amount=total_amount,
            received_amount=total_amount,
            transfer_content=locked_order.order_code,
            paid_at=now,
        )

        if total_amount > 0:
            WalletTransaction.objects.create(
                wallet=wallet,
                transaction_type=WalletTransaction.TransactionType.PAYMENT,
                amount=total_amount,
                balance_before=balance_before,
                balance_after=balance_after,
                reference_code=locked_order.order_code,
                order=locked_order,
                payment=payment,
                idempotency_key=idempotency_key,
                note=f"Thanh toán đơn hàng {locked_order.order_code} bằng Ví LearnHub",
            )

        locked_order.status = Order.Status.PAID
        locked_order.paid_at = now
        locked_order.save(update_fields=["status", "paid_at", "updated_at"])

        from orders.services.enrollment_adapter import ensure_enrollments_for_order

        ensure_enrollments_for_order(locked_order)

        transaction.on_commit(
            lambda: order_paid.send(sender=Payment, order=locked_order, payment=payment)
        )
        return payment


def refund_to_wallet(order: Order, *, note: str = "") -> Optional[WalletTransaction]:
    """
    Mandatory Week 3 handoff contract (for Trang #51 - REQ-PAY-07).
    Credits order.total_amount back to order.user's Wallet inside transaction.atomic()
    with select_for_update() and idempotency key `refund:order:<order.pk>`.
    Calling this function repeatedly for the same order will NEVER credit twice.
    """
    if order is None or order.pk is None:
        raise WalletError("Đơn hàng không hợp lệ để hoàn tiền.")

    idempotency_key = f"refund:order:{order.pk}"

    with transaction.atomic():
        locked_order = Order.objects.select_for_update().get(pk=order.pk)

        existing_tx = WalletTransaction.objects.filter(idempotency_key=idempotency_key).first()
        if existing_tx is not None:
            return existing_tx

        if locked_order.status == Order.Status.REFUNDED:
            return None

        if locked_order.status != Order.Status.PAID:
            raise WalletError(
                f"Chỉ có thể hoàn tiền cho đơn hàng đã thanh toán (trạng thái hiện tại: {locked_order.status})."
            )

        wallet = get_or_create_wallet(locked_order.user)
        wallet = Wallet.objects.select_for_update().get(pk=wallet.pk)

        refund_amount = Decimal(locked_order.total_amount)
        succeeded_payment = (
            Payment.objects.select_for_update()
            .filter(order=locked_order, status=Payment.Status.SUCCEEDED)
            .order_by("-paid_at", "-id")
            .first()
        )

        tx = None
        if refund_amount > 0:
            balance_before = Decimal(wallet.balance)
            balance_after = balance_before + refund_amount
            wallet.balance = balance_after
            wallet.save(update_fields=["balance", "updated_at"])

            tx = WalletTransaction.objects.create(
                wallet=wallet,
                transaction_type=WalletTransaction.TransactionType.REFUND,
                amount=refund_amount,
                balance_before=balance_before,
                balance_after=balance_after,
                reference_code=locked_order.order_code,
                order=locked_order,
                payment=succeeded_payment,
                idempotency_key=idempotency_key,
                note=note or f"Hoàn tiền đơn hàng {locked_order.order_code} về Ví LearnHub",
            )

        locked_order.status = Order.Status.REFUNDED
        locked_order.save(update_fields=["status", "updated_at"])

        if succeeded_payment is not None:
            succeeded_payment.status = Payment.Status.REFUNDED
            succeeded_payment.save(update_fields=["status", "updated_at"])

        return tx
