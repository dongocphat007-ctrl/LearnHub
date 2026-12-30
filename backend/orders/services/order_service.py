from datetime import timedelta
from decimal import Decimal
import secrets
from typing import Iterable

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.utils import timezone

from courses.models import Course
from orders.models import Cart, CartItem, Order, OrderItem
from orders.services.enrollment_adapter import (
    ensure_enrollments_for_order,
    user_owns_course,
)


def generate_order_code(now=None) -> str:
    """REQ-ORDER-02: Generate alphanumeric order code matching LHYYYYMMDDNNN (no special chars)."""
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
            candidate = f"{prefix}{secrets.randbelow(900000) + 100000}"
            if not Order.objects.filter(order_code=candidate).exists():
                return candidate


def _create_order_record_safely(
    *,
    now,
    user,
    status: str,
    subtotal: Decimal,
    paid_at=None,
    max_attempts: int = 10,
) -> Order:
    """
    Create an Order while safely retrying on rare concurrent `order_code` collisions
    using nested savepoints so concurrent checkouts never raise HTTP 500.
    """
    dt = timezone.localtime(now)
    prefix = f"LH{dt.strftime('%Y%m%d')}"
    last_exc = None

    for attempt in range(max_attempts):
        candidate = (
            generate_order_code(now)
            if attempt == 0
            else f"{prefix}{secrets.randbelow(900000) + 100000}"
        )
        try:
            with transaction.atomic():
                return Order.objects.create(
                    order_code=candidate,
                    user=user,
                    status=status,
                    subtotal_amount=subtotal,
                    total_amount=subtotal,
                    expires_at=now + timedelta(minutes=30),
                    paid_at=paid_at,
                )
        except IntegrityError as exc:
            last_exc = exc
            if not Order.objects.filter(order_code=candidate).exists():
                raise

    raise ValidationError("Không thể sinh mã đơn hàng duy nhất, vui lòng thử lại.") from last_exc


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


def create_order_from_courses(
    user,
    courses: Iterable[Course],
    *,
    at=None,
) -> Order:
    """
    REQ-ORDER-02: Create an Order + OrderItem price snapshots inside transaction.atomic().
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
    subtotal = sum((Decimal(course.price) for course in unique_courses), Decimal("0"))
    is_free_order = subtotal == Decimal("0")

    with transaction.atomic():
        order = _create_order_record_safely(
            now=now,
            user=user,
            status=Order.Status.PAID if is_free_order else Order.Status.PENDING,
            subtotal=subtotal,
            paid_at=now if is_free_order else None,
        )

        for course in unique_courses:
            price = Decimal(course.price)
            OrderItem.objects.create(
                order=order,
                course=course,
                course_title_snapshot=course.title,
                original_price_snapshot=price,
                unit_price_snapshot=price,
            )

        if is_free_order:
            from payments.models import Payment
            from payments.signals import order_paid

            free_payment = Payment.objects.create(
                order=order,
                provider=Payment.Provider.MANUAL,
                method=Payment.Method.WALLET,
                status=Payment.Status.SUCCEEDED,
                amount=Decimal("0"),
                received_amount=Decimal("0"),
                transfer_content=order.order_code,
                provider_transaction_id=f"FREE-{order.order_code}",
                raw_response={"reason": "free_order_zero_amount"},
                paid_at=now,
            )
            ensure_enrollments_for_order(order)
            transaction.on_commit(
                lambda: order_paid.send(sender=Payment, order=order, payment=free_payment)
            )

        return order


def create_order_from_cart(user, *, at=None) -> Order:
    """REQ-ORDER-02: Create an Order from user's Cart items and clear the cart atomically."""
    with transaction.atomic():
        cart = Cart.objects.select_for_update().filter(user=user).first()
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
        order = create_order_from_courses(user=user, courses=courses, at=at)
        CartItem.objects.filter(cart=cart).delete()
        return order
