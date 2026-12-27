from typing import Optional

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.utils import timezone

from orders.models import Order
from payments.models import Payment, PaymentReconciliationLog
from payments.signals import order_paid


def is_admin_user(user) -> bool:
    return bool(
        user
        and user.is_authenticated
        and (
            user.is_superuser
            or user.is_staff
            or getattr(user, "role", "") == "admin"
        )
    )


def _require_admin(actor) -> None:
    if not is_admin_user(actor):
        raise PermissionDenied("Chỉ Quản trị viên mới được thực hiện thao tác đối soát.")


def approve_reconciliation(
    payment: Payment,
    actor,
    *,
    note: str = "",
    target_order: Optional[Order] = None,
) -> Payment:
    """
    REQ-PAY-03: Admin manually approves a `needs_reconciliation` Payment,
    marks Payment=succeeded and Order=paid, logs PaymentReconciliationLog,
    and dispatches `order_paid` in transaction.on_commit().
    """
    _require_admin(actor)
    now = timezone.now()

    with transaction.atomic():
        locked_payment = Payment.objects.select_for_update().get(pk=payment.pk)
        if locked_payment.status != Payment.Status.NEEDS_RECONCILIATION:
            raise ValidationError("Giao dịch này không ở trạng thái cần đối soát.")

        order_to_link = target_order or locked_payment.order
        if order_to_link is None:
            raise ValidationError("Vui lòng chọn đơn hàng hợp lệ để xác nhận giao dịch.")

        locked_order = Order.objects.select_for_update().get(pk=order_to_link.pk)
        if locked_order.status == Order.Status.PAID:
            raise ValidationError(f"Đơn hàng {locked_order.order_code} đã được thanh toán trước đó.")

        previous_status = locked_payment.status
        locked_payment.order = locked_order
        locked_payment.status = Payment.Status.SUCCEEDED
        locked_payment.paid_at = now
        locked_payment.save(update_fields=["order", "status", "paid_at", "updated_at"])

        locked_order.status = Order.Status.PAID
        locked_order.paid_at = now
        locked_order.save(update_fields=["status", "paid_at", "updated_at"])

        from orders.services.enrollment_adapter import ensure_enrollments_for_order

        ensure_enrollments_for_order(locked_order)

        PaymentReconciliationLog.objects.create(
            payment=locked_payment,
            actor=actor,
            action=PaymentReconciliationLog.Action.APPROVED,
            previous_status=previous_status,
            new_status=Payment.Status.SUCCEEDED,
            note=note or "Admin xác nhận đối soát thủ công.",
        )

        transaction.on_commit(
            lambda: order_paid.send(sender=Payment, order=locked_order, payment=locked_payment)
        )
        return locked_payment


def reject_reconciliation(
    payment: Payment,
    actor,
    *,
    note: str = "",
) -> Payment:
    """
    REQ-PAY-03: Admin manually rejects a `needs_reconciliation` Payment,
    marks Payment=failed (and Order=cancelled if still needs_reconciliation),
    and records PaymentReconciliationLog.
    """
    _require_admin(actor)

    with transaction.atomic():
        locked_payment = Payment.objects.select_for_update().get(pk=payment.pk)
        if locked_payment.status != Payment.Status.NEEDS_RECONCILIATION:
            raise ValidationError("Giao dịch này không ở trạng thái cần đối soát.")

        previous_status = locked_payment.status
        locked_payment.status = Payment.Status.FAILED
        locked_payment.save(update_fields=["status", "updated_at"])

        if locked_payment.order_id is not None:
            locked_order = Order.objects.select_for_update().get(pk=locked_payment.order_id)
            if locked_order.status == Order.Status.NEEDS_RECONCILIATION:
                locked_order.status = Order.Status.CANCELLED
                locked_order.save(update_fields=["status", "updated_at"])

        PaymentReconciliationLog.objects.create(
            payment=locked_payment,
            actor=actor,
            action=PaymentReconciliationLog.Action.REJECTED,
            previous_status=previous_status,
            new_status=Payment.Status.FAILED,
            note=note or "Admin từ chối đối soát thủ công.",
        )
        return locked_payment
