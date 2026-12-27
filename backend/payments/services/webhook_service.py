from decimal import Decimal, InvalidOperation
import hmac
import os
import re

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from orders.models import Order
from payments.models import Payment, PaymentReconciliationLog, WalletTopUp
from payments.services.wallet_service import process_topup_webhook
from payments.signals import order_paid


TOPUP_CODE_PATTERN = re.compile(r"\b(NAP[A-Za-z0-9]+)\b", re.IGNORECASE)
ORDER_CODE_PATTERN = re.compile(r"\b(LH[A-Za-z0-9]+)\b", re.IGNORECASE)


def verify_sepay_api_key(auth_header: str) -> bool:
    """Verify `Authorization: Apikey <SEPAY_WEBHOOK_API_KEY>` in constant time."""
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


def extract_transfer_code(payload: dict) -> tuple[str, str]:
    """
    Extract either a wallet topup code (`NAP...`) or order code (`LH...`)
    from SePay webhook payload (`code` or `content`).
    """
    candidates = [
        str(payload.get("code") or "").strip(),
        str(payload.get("content") or "").strip(),
        str(payload.get("description") or "").strip(),
    ]
    for text in candidates:
        if not text:
            continue
        topup_match = TOPUP_CODE_PATTERN.search(text)
        if topup_match:
            return ("topup", topup_match.group(1).upper())
        order_match = ORDER_CODE_PATTERN.search(text)
        if order_match:
            return ("order", order_match.group(1).upper())
    fallback = next((text for text in candidates if text), "")
    return ("unknown", fallback[:64])


def process_sepay_webhook(payload: dict) -> dict:
    """
    Canonical SePay webhook processor used by BOTH the real webhook endpoint (REQ-PAY-02/03)
    and the DEBUG=True simulator (REQ-PAY-04).
    - Ignores outgoing transfers (`transferType != 'in'`).
    - Deduplicates by `provider_transaction_id`.
    - Handles wallet top-ups (`NAP...`) via `process_topup_webhook`.
    - Matches order code (`LH...`) and exact amount inside transaction.atomic() + select_for_update().
    - Flags underpayment, overpayment, expired order, or wrong content as `needs_reconciliation`
      with a `PaymentReconciliationLog` entry.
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

    if (
        Payment.objects.filter(provider_transaction_id=provider_tx_id).exists()
        or WalletTopUp.objects.filter(provider_transaction_id=provider_tx_id).exists()
    ):
        return {
            "status": "duplicate",
            "provider_transaction_id": provider_tx_id,
        }

    code_kind, extracted_code = extract_transfer_code(payload)
    if code_kind == "topup":
        return process_topup_webhook(payload, extracted_code, provider_tx_id)

    now = timezone.now()
    with transaction.atomic():
        if Payment.objects.filter(provider_transaction_id=provider_tx_id).exists():
            return {
                "status": "duplicate",
                "provider_transaction_id": provider_tx_id,
            }

        if code_kind != "order":
            reason = (
                f"Sai nội dung chuyển khoản: không tách được mã đơn hàng từ '{extracted_code}'."
            )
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

        from orders.services.enrollment_adapter import ensure_enrollments_for_order

        ensure_enrollments_for_order(order)

        transaction.on_commit(
            lambda: order_paid.send(sender=Payment, order=order, payment=payment)
        )
        return {
            "status": "succeeded",
            "payment": payment,
            "order": order,
        }
