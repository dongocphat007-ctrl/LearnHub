from datetime import timedelta
from decimal import Decimal
import secrets
from typing import Iterable, Optional

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from courses.models import Course
from orders.models import Cart, CartItem, Combo, Order, OrderItem
from orders.services.enrollment_adapter import user_owns_course
from orders.services.pricing_service import calculate_order_pricing, get_effective_price
from orders.services.voucher_service import consume_voucher


def expire_overdue_orders(*, user=None, now=None) -> int:
    """
    REQ-ORDER-02: Automatically mark pending orders past their 30-minute `expires_at`
    window as `expired` (and mark their pending payments as `failed`).
    """
    current_time = now or timezone.now()
    qs = Order.objects.filter(
        status=Order.Status.PENDING,
        expires_at__lt=current_time,
    )
    if user is not None:
        qs = qs.filter(user=user)

    overdue_ids = list(qs.values_list("pk", flat=True))
    if not overdue_ids:
        return 0

    from payments.models import Payment

    with transaction.atomic():
        updated = Order.objects.filter(
            pk__in=overdue_ids,
            status=Order.Status.PENDING,
            expires_at__lt=current_time,
        ).update(status=Order.Status.EXPIRED, updated_at=current_time)
        Payment.objects.filter(
            order_id__in=overdue_ids,
            status=Payment.Status.PENDING,
        ).update(status=Payment.Status.FAILED, updated_at=current_time)
        return updated


def expire_order_if_overdue(order: Order, *, now=None) -> bool:
    """Check a single order and mark it `expired` if pending past `expires_at`."""
    current_time = now or timezone.now()
    if order.status != Order.Status.PENDING or not order.expires_at or order.expires_at >= current_time:
        return False

    from payments.models import Payment

    with transaction.atomic():
        updated = Order.objects.filter(
            pk=order.pk,
            status=Order.Status.PENDING,
            expires_at__lt=current_time,
        ).update(status=Order.Status.EXPIRED, updated_at=current_time)
        if updated:
            Payment.objects.filter(
                order_id=order.pk,
                status=Payment.Status.PENDING,
            ).update(status=Payment.Status.FAILED, updated_at=current_time)
            order.status = Order.Status.EXPIRED
            return True
    return False


def generate_order_code(now=None) -> str:
    """Generate alphanumeric order code matching LHYYYYMMDDNNN... (no special chars)."""
    dt = timezone.localtime(now or timezone.now())
    prefix = f"LH{dt.strftime('%Y%m%d')}"
    existing_count = Order.objects.filter(order_code__startswith=prefix).count()
    seq = existing_count + 1
    while True:
        candidate = f"{prefix}{seq:03d}"
        if not Order.objects.filter(order_code=candidate).exists():
            return candidate
        seq += 1
        if seq > 99999:
            candidate = f"{prefix}{secrets.token_hex(3).upper()}"
            if not Order.objects.filter(order_code=candidate).exists():
                return candidate


def _allocate_combo_unit_prices(courses: list[Course], combo_price: Decimal) -> list[Decimal]:
    """Allocate combo_price proportionally across combo courses so sum(unit_prices) == combo_price."""
    combo_price = Decimal(combo_price)
    if not courses:
        return []
    base_prices = [get_effective_price(course) for course in courses]
    total_base = sum(base_prices, Decimal("0"))
    allocated: list[Decimal] = []
    remaining = combo_price

    for idx, base in enumerate(base_prices):
        if idx == len(base_prices) - 1:
            allocated.append(max(Decimal("0"), remaining))
        elif total_base > 0:
            share = (combo_price * base / total_base).quantize(Decimal("1"))
            share = min(share, remaining)
            allocated.append(share)
            remaining -= share
        else:
            share = (combo_price / Decimal(len(base_prices))).quantize(Decimal("1"))
            share = min(share, remaining)
            allocated.append(share)
            remaining -= share
    return allocated


def create_order_from_courses(
    user,
    courses: Iterable[Course],
    *,
    voucher_code: Optional[str] = None,
    combo: Optional[Combo] = None,
    at=None,
) -> Order:
    """
    Create an Order + OrderItem snapshots inside transaction.atomic().
    Uses get_effective_price(course) (or combo.combo_price), consumes Voucher atomically,
    and applies automatic .edu.vn scholarship discount.
    """
    course_list = list(courses)
    if not course_list:
        raise ValidationError("Không có khóa học nào để tạo đơn hàng.")

    seen_ids = set()
    unique_courses: list[Course] = []
    for course in course_list:
        if course.status != Course.Status.PUBLISHED:
            raise ValidationError(f"Khóa học '{course.title}' hiện chưa được xuất bản.")
        if user_owns_course(user, course.pk):
            raise ValidationError(f"Bạn đã sở hữu khóa học '{course.title}' rồi.")
        if course.pk not in seen_ids:
            seen_ids.add(course.pk)
            unique_courses.append(course)

    now = at or timezone.now()
    override_subtotal = combo.combo_price if combo is not None else None

    with transaction.atomic():
        consumed_voucher = None
        if voucher_code:
            consumed_voucher = consume_voucher(voucher_code, user=user, at=now)

        pricing = calculate_order_pricing(
            user=user,
            courses=unique_courses,
            voucher=consumed_voucher,
            override_subtotal=override_subtotal,
            at=now,
        )

        order = Order.objects.create(
            order_code=generate_order_code(now),
            user=user,
            voucher=consumed_voucher,
            status=Order.Status.PENDING,
            subtotal_amount=pricing.subtotal_amount,
            voucher_discount_amount=pricing.voucher_discount_amount,
            edu_discount_amount=pricing.edu_discount_amount,
            total_amount=pricing.total_amount,
            expires_at=now + timedelta(minutes=30),
        )

        if combo is not None:
            unit_prices = _allocate_combo_unit_prices(unique_courses, combo.combo_price)
        else:
            unit_prices = [get_effective_price(course, at=now) for course in unique_courses]

        for course, unit_price in zip(unique_courses, unit_prices):
            OrderItem.objects.create(
                order=order,
                course=course,
                course_title_snapshot=course.title,
                original_price_snapshot=Decimal(course.price),
                unit_price_snapshot=unit_price,
            )

        return order


def create_order_from_cart(user, *, voucher_code: Optional[str] = None, at=None) -> Order:
    """Create an Order from user's Cart items and clear the cart in the same transaction."""
    with transaction.atomic():
        cart = Cart.objects.filter(user=user).first()
        if cart is None:
            raise ValidationError("Giỏ hàng của bạn đang trống.")

        cart_items = list(
            CartItem.objects.filter(cart=cart)
            .select_related("course")
            .order_by("added_at")
        )
        if not cart_items:
            raise ValidationError("Giỏ hàng của bạn đang trống.")

        courses = [item.course for item in cart_items]

        order = create_order_from_courses(
            user=user,
            courses=courses,
            voucher_code=voucher_code,
            at=at,
        )
        CartItem.objects.filter(cart=cart).delete()
        return order


def create_combo_order(user, combo: Combo, *, voucher_code: Optional[str] = None, at=None) -> Order:
    """REQ-ORDER-05: Create an Order for an active Combo at combo_price."""
    now = at or timezone.now()
    if not combo.is_available(at=now):
        raise ValidationError("Combo này hiện không còn hiệu lực.")
    courses = list(combo.courses.all())
    if not courses:
        raise ValidationError("Combo chưa có khóa học nào.")
    return create_order_from_courses(
        user=user,
        courses=courses,
        voucher_code=voucher_code,
        combo=combo,
        at=now,
    )
