from datetime import timedelta
from decimal import Decimal
import secrets
from typing import Iterable

from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from courses.models import Course
from orders.models import Cart, CartItem, Order, OrderItem
from orders.services.enrollment_adapter import user_owns_course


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
            candidate = f"{prefix}{secrets.token_hex(3).upper()}"
            if not Order.objects.filter(order_code=candidate).exists():
                return candidate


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

    with transaction.atomic():
        order = Order.objects.create(
            order_code=generate_order_code(now),
            user=user,
            status=Order.Status.PENDING,
            subtotal_amount=subtotal,
            total_amount=subtotal,
            expires_at=now + timedelta(minutes=30),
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

        return order


def create_order_from_cart(user, *, at=None) -> Order:
    """REQ-ORDER-02: Create an Order from user's Cart items and clear the cart atomically."""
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
        order = create_order_from_courses(user=user, courses=courses, at=at)
        CartItem.objects.filter(cart=cart).delete()
        return order
