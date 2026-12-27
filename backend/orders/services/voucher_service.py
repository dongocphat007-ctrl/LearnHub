from decimal import Decimal, ROUND_HALF_UP
from typing import Optional

from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import F
from django.utils import timezone

from orders.models import Voucher


class VoucherError(ValidationError):
    """Domain validation error for voucher application/consumption."""


def normalize_voucher_code(code: str) -> str:
    return (code or "").strip().upper()


def _validate_voucher_instance(voucher: Voucher, *, user=None, at=None) -> Voucher:
    now = at or timezone.now()
    if not voucher.is_active:
        raise VoucherError("Mã giảm giá hiện không còn hoạt động.")
    if now < voucher.valid_from:
        raise VoucherError("Mã giảm giá chưa đến thời gian áp dụng.")
    if now > voucher.valid_until:
        raise VoucherError("Mã giảm giá đã hết hạn sử dụng.")
    if voucher.used_count >= voucher.usage_limit:
        raise VoucherError("Mã giảm giá đã hết lượt sử dụng.")
    if voucher.assigned_user_id is not None:
        if user is None or getattr(user, "pk", None) != voucher.assigned_user_id:
            raise VoucherError("Mã giảm giá này chỉ áp dụng cho tài khoản được cấp.")
    return voucher


def validate_voucher(code: str, *, user=None, at=None) -> Voucher:
    """Validate a voucher code without consuming a usage slot."""
    normalized = normalize_voucher_code(code)
    if not normalized:
        raise VoucherError("Vui lòng nhập mã giảm giá.")

    voucher = Voucher.objects.filter(code__iexact=normalized).first()
    if voucher is None:
        raise VoucherError("Mã giảm giá không tồn tại.")
    return _validate_voucher_instance(voucher, user=user, at=at)


def calculate_voucher_discount(voucher: Optional[Voucher], subtotal: Decimal) -> Decimal:
    """Calculate VND discount for a validated voucher respecting max_discount_amount."""
    subtotal = Decimal(subtotal)
    if voucher is None or subtotal <= 0:
        return Decimal("0")

    raw_discount = (subtotal * Decimal(voucher.discount_percent) / Decimal("100")).quantize(
        Decimal("1"),
        rounding=ROUND_HALF_UP,
    )
    if voucher.max_discount_amount > 0:
        raw_discount = min(raw_discount, Decimal(voucher.max_discount_amount))
    return min(raw_discount, subtotal)


def consume_voucher(code: str, *, user=None, at=None) -> Voucher:
    """
    REQ-ORDER-03: Atomically validate and increment Voucher.used_count inside
    transaction.atomic() with select_for_update() to prevent race-condition oversubscription.
    """
    normalized = normalize_voucher_code(code)
    if not normalized:
        raise VoucherError("Vui lòng nhập mã giảm giá.")

    with transaction.atomic():
        voucher = (
            Voucher.objects.select_for_update()
            .filter(code__iexact=normalized)
            .first()
        )
        if voucher is None:
            raise VoucherError("Mã giảm giá không tồn tại.")

        _validate_voucher_instance(voucher, user=user, at=at)

        updated = Voucher.objects.filter(
            pk=voucher.pk,
            used_count__lt=F("usage_limit"),
        ).update(used_count=F("used_count") + 1)
        if updated != 1:
            raise VoucherError("Mã giảm giá đã hết lượt sử dụng.")

        voucher.refresh_from_db()
        return voucher
