from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Iterable, Optional

from django.conf import settings
from django.utils import timezone

from orders.models import FlashSale, Voucher


DEFAULT_EDU_SCHOLARSHIP_PERCENT = 10
DEFAULT_EDU_SCHOLARSHIP_MAX_DISCOUNT = Decimal("200000")


@dataclass(frozen=True)
class EffectivePriceInfo:
    original_price: Decimal
    effective_price: Decimal
    is_flash_sale: bool
    flash_sale: Optional[FlashSale]
    ends_at: Optional[object]
    discount_percent: int


@dataclass(frozen=True)
class PricingBreakdown:
    subtotal_amount: Decimal
    voucher: Optional[Voucher]
    voucher_discount_amount: Decimal
    edu_discount_amount: Decimal
    total_amount: Decimal
    is_edu_eligible: bool


def _round_vnd(value: Decimal) -> Decimal:
    return value.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def get_active_flash_sale(course, *, at=None) -> Optional[FlashSale]:
    """Return the lowest-priced active FlashSale for a course at time `at`."""
    if course is None or getattr(course, "pk", None) is None:
        return None
    now = at or timezone.now()
    course_price = Decimal(course.price)
    return (
        FlashSale.objects.filter(
            course_id=course.pk,
            is_active=True,
            starts_at__lte=now,
            ends_at__gt=now,
            sale_price__lt=course_price,
        )
        .order_by("sale_price", "ends_at")
        .first()
    )


def get_effective_price(course, *, at=None) -> Decimal:
    """
    Shared contract (REQ-ORDER-05) used by course list/detail, cart, and checkout.
    Returns active FlashSale price when running and lower than course.price;
    otherwise returns course.price.
    """
    base_price = Decimal(course.price)
    active_sale = get_active_flash_sale(course, at=at)
    if active_sale is not None and active_sale.sale_price < base_price:
        return Decimal(active_sale.sale_price)
    return base_price


def get_effective_price_info(course, *, at=None) -> EffectivePriceInfo:
    original_price = Decimal(course.price)
    active_sale = get_active_flash_sale(course, at=at)
    if active_sale is not None and active_sale.sale_price < original_price:
        effective_price = Decimal(active_sale.sale_price)
        discount_pct = 0
        if original_price > 0:
            discount_pct = int(
                ((original_price - effective_price) * Decimal("100") / original_price).quantize(
                    Decimal("1"), rounding=ROUND_HALF_UP
                )
            )
        return EffectivePriceInfo(
            original_price=original_price,
            effective_price=effective_price,
            is_flash_sale=True,
            flash_sale=active_sale,
            ends_at=active_sale.ends_at,
            discount_percent=discount_pct,
        )
    return EffectivePriceInfo(
        original_price=original_price,
        effective_price=original_price,
        is_flash_sale=False,
        flash_sale=None,
        ends_at=None,
        discount_percent=0,
    )


def is_edu_email(user_or_email) -> bool:
    """REQ-ORDER-04: Return True when email ends with .edu.vn."""
    if user_or_email is None:
        return False
    email = user_or_email if isinstance(user_or_email, str) else getattr(user_or_email, "email", "")
    normalized = (email or "").strip().lower()
    return normalized.endswith(".edu.vn") and "@" in normalized


def calculate_edu_discount(user_or_email, amount: Decimal) -> Decimal:
    """REQ-ORDER-04: Calculate automatic .edu.vn scholarship discount with configured cap."""
    amount = Decimal(amount)
    if amount <= 0 or not is_edu_email(user_or_email):
        return Decimal("0")

    percent = int(getattr(settings, "EDU_SCHOLARSHIP_DISCOUNT_PERCENT", DEFAULT_EDU_SCHOLARSHIP_PERCENT))
    max_discount = Decimal(
        str(getattr(settings, "EDU_SCHOLARSHIP_MAX_DISCOUNT", DEFAULT_EDU_SCHOLARSHIP_MAX_DISCOUNT))
    )
    if percent <= 0 or max_discount <= 0:
        return Decimal("0")

    raw_discount = _round_vnd(amount * Decimal(percent) / Decimal("100"))
    return min(raw_discount, max_discount, amount)


def calculate_order_pricing(
    user,
    courses: Iterable,
    *,
    voucher: Optional[Voucher] = None,
    voucher_code: Optional[str] = None,
    override_subtotal: Optional[Decimal] = None,
    at=None,
) -> PricingBreakdown:
    """
    Compute subtotal (via get_effective_price), voucher discount, .edu.vn scholarship discount,
    and final total_amount.
    """
    from orders.services.voucher_service import calculate_voucher_discount, validate_voucher

    now = at or timezone.now()
    if override_subtotal is not None:
        subtotal = Decimal(override_subtotal)
    else:
        subtotal = sum((get_effective_price(course, at=now) for course in courses), Decimal("0"))

    resolved_voucher = voucher
    if resolved_voucher is None and voucher_code:
        resolved_voucher = validate_voucher(voucher_code, user=user, at=now)

    voucher_discount = Decimal("0")
    if resolved_voucher is not None:
        voucher_discount = calculate_voucher_discount(resolved_voucher, subtotal)

    after_voucher = max(Decimal("0"), subtotal - voucher_discount)
    edu_eligible = is_edu_email(user)
    edu_discount = calculate_edu_discount(user, after_voucher)
    total_amount = max(Decimal("0"), after_voucher - edu_discount)

    return PricingBreakdown(
        subtotal_amount=subtotal,
        voucher=resolved_voucher,
        voucher_discount_amount=voucher_discount,
        edu_discount_amount=edu_discount,
        total_amount=total_amount,
        is_edu_eligible=edu_eligible,
    )
