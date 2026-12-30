from decimal import Decimal, InvalidOperation
import hmac
import os
import re
from urllib.parse import urlencode

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.utils import timezone

from orders.models import Order
from orders.services.enrollment_adapter import ensure_enrollments_for_order
from payments.models import Payment, PaymentReconciliationLog
from payments.signals import order_paid


ORDER_CODE_PATTERN = re.compile(
    r"(?<![A-Za-z0-9])(LH\d{8}[A-Za-z0-9]{3,})(?![A-Za-z0-9])",
    re.IGNORECASE,
)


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


def verify_sepay_api_key(auth_header: str) -> bool:
    """REQ-PAY-02: Verify `Authorization: Apikey <SEPAY_WEBHOOK_API_KEY>` in constant time."""
    expected = getattr(settings, "SEPAY_WEBHOOK_API_KEY", None) or os.getenv(
        "SEPAY_WEBHOOK_API_KEY", ""
    )
    if not expected or not auth_header:
        return False
    parts = auth_header.strip().split(None, 1)
    if len(parts) != 2 or parts[0].lower() != "apikey":
        return False
    provided = parts[1].strip()
    return hmac.compare_digest(provided, expected)


def extract_order_code(payload: dict) -> tuple[str, str]:
    """Extract alphanumeric order code (`LH...`) from SePay payload."""
    candidates = [
        str(payload.get("code") or "").strip(),
        str(payload.get("content") or "").strip(),
        str(payload.get("description") or "").strip(),
    ]
    for text in candidates:
        if not text:
            continue
        match = ORDER_CODE_PATTERN.search(text)
        if match:
            return ("order", match.group(1).upper())
    fallback = next((text for text in candidates if text), "")
    return ("unknown", fallback[:64])


def process_sepay_webhook(payload: dict) -> dict:
    """
    REQ-PAY-02: Process incoming SePay webhook idempotently inside
    transaction.atomic() + select_for_update().
    """
    if not isinstance(payload, dict):
        raise ValidationError("Payload webhook phải là đối tượng JSON.")

    transfer_type = str(payload.get("transferType", "")).strip().lower()
    if transfer_type != "in":
        return {"status": "ignored", "reason": "Chỉ xử lý giao dịch tiền vào (transferType=in)."}

    provider_tx_id = str(payload.get("id", "")).strip()
    if not provider_tx_id:
        raise ValidationError("Thiếu mã giao dịch SePay (id).")

    try:
        received_amount = Decimal(str(payload.get("transferAmount", "")))
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise ValidationError("Số tiền giao dịch (transferAmount) không hợp lệ.") from exc

    if received_amount <= 0:
        raise ValidationError("Số tiền giao dịch phải lớn hơn 0.")

    if Payment.objects.filter(provider_transaction_id=provider_tx_id).exists():
        return {"status": "duplicate", "provider_transaction_id": provider_tx_id}

    code_kind, extracted_code = extract_order_code(payload)
    now = timezone.now()

    try:
        with transaction.atomic():
            if Payment.objects.filter(provider_transaction_id=provider_tx_id).exists():
                return {"status": "duplicate", "provider_transaction_id": provider_tx_id}

            if code_kind != "order":
                reason = f"Sai nội dung chuyển khoản: không tách được mã đơn hàng từ '{extracted_code}'."
                payment = Payment.objects.create(
                    order=None,
                    provider=Payment.Provider.SEPAY,
                    method=Payment.Method.BANK_TRANSFER_QR,
                    status=Payment.Status.NEEDS_RECONCILIATION,
                    amount=Decimal("0"),
                    received_amount=received_amount,
                    transfer_content=extracted_code[:64],
                    provider_transaction_id=provider_tx_id,
                    raw_response=payload,
                )
                PaymentReconciliationLog.objects.create(
                    payment=payment,
                    actor=None,
                    action=PaymentReconciliationLog.Action.FLAGGED,
                    previous_status="none",
                    new_status=Payment.Status.NEEDS_RECONCILIATION,
                    note=reason,
                )
                return {
                    "status": "needs_reconciliation",
                    "payment": payment,
                    "order": None,
                    "reason": reason,
                }

            order = (
                Order.objects.select_for_update()
                .filter(order_code__iexact=extracted_code)
                .first()
            )
            if Payment.objects.filter(provider_transaction_id=provider_tx_id).exists():
                return {"status": "duplicate", "provider_transaction_id": provider_tx_id}

            if order is None:
                reason = f"Sai nội dung chuyển khoản: không tìm thấy đơn hàng {extracted_code}."
                payment = Payment.objects.create(
                    order=None,
                    provider=Payment.Provider.SEPAY,
                    method=Payment.Method.BANK_TRANSFER_QR,
                    status=Payment.Status.NEEDS_RECONCILIATION,
                    amount=Decimal("0"),
                    received_amount=received_amount,
                    transfer_content=extracted_code[:64],
                    provider_transaction_id=provider_tx_id,
                    raw_response=payload,
                )
                PaymentReconciliationLog.objects.create(
                    payment=payment,
                    actor=None,
                    action=PaymentReconciliationLog.Action.FLAGGED,
                    previous_status="none",
                    new_status=Payment.Status.NEEDS_RECONCILIATION,
                    note=reason,
                )
                return {
                    "status": "needs_reconciliation",
                    "payment": payment,
                    "order": None,
                    "reason": reason,
                }

            payment = (
                Payment.objects.select_for_update()
                .filter(
                    order=order,
                    provider=Payment.Provider.SEPAY,
                    status=Payment.Status.PENDING,
                    provider_transaction_id__isnull=True,
                )
                .order_by("-created_at")
                .first()
            )
            previous_status = payment.status if payment is not None else "none"
            if payment is None:
                payment = Payment(
                    order=order,
                    provider=Payment.Provider.SEPAY,
                    method=Payment.Method.BANK_TRANSFER_QR,
                    amount=order.total_amount,
                )

            discrepancy_reason = None
            if order.status != Order.Status.PENDING:
                discrepancy_reason = (
                    f"Đơn hàng {order.order_code} đang ở trạng thái '{order.status}', "
                    f"nhận thêm {received_amount} VND cần đối soát."
                )
            elif order.expires_at and order.expires_at < now:
                discrepancy_reason = (
                    f"Đơn hàng {order.order_code} đã quá hạn thanh toán ({order.expires_at.isoformat()}), "
                    f"nhận {received_amount} VND cần đối soát."
                )
            elif received_amount < order.total_amount:
                discrepancy_reason = (
                    f"Chuyển thiếu cho đơn {order.order_code}: "
                    f"cần {order.total_amount} VND, thực nhận {received_amount} VND."
                )
            elif received_amount > order.total_amount:
                discrepancy_reason = (
                    f"Chuyển thừa cho đơn {order.order_code}: "
                    f"cần {order.total_amount} VND, thực nhận {received_amount} VND."
                )

            payment.received_amount = received_amount
            payment.transfer_content = extracted_code[:64]
            payment.provider_transaction_id = provider_tx_id
            payment.raw_response = payload

            if discrepancy_reason:
                payment.status = Payment.Status.NEEDS_RECONCILIATION
                payment.save()

                if order.status == Order.Status.PENDING:
                    order.status = Order.Status.NEEDS_RECONCILIATION
                    order.save(update_fields=["status", "updated_at"])

                PaymentReconciliationLog.objects.create(
                    payment=payment,
                    actor=None,
                    action=PaymentReconciliationLog.Action.FLAGGED,
                    previous_status=previous_status,
                    new_status=Payment.Status.NEEDS_RECONCILIATION,
                    note=discrepancy_reason,
                )
                return {
                    "status": "needs_reconciliation",
                    "payment": payment,
                    "order": order,
                    "reason": discrepancy_reason,
                }

            payment.status = Payment.Status.SUCCEEDED
            payment.paid_at = now
            payment.save()

            order.status = Order.Status.PAID
            order.paid_at = now
            order.save(update_fields=["status", "paid_at", "updated_at"])

            ensure_enrollments_for_order(order)

            transaction.on_commit(
                lambda: order_paid.send(sender=Payment, order=order, payment=payment)
            )
            return {
                "status": "succeeded",
                "payment": payment,
                "order": order,
            }
    except IntegrityError:
        if Payment.objects.filter(provider_transaction_id=provider_tx_id).exists():
            return {"status": "duplicate", "provider_transaction_id": provider_tx_id}
        raise
