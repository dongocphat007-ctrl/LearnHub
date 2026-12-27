from typing import Optional, Union

from django.core.exceptions import ValidationError
from django.db import transaction

from courses.models import Course
from orders.models import Cart, CartItem
from orders.services.enrollment_adapter import user_owns_course
from orders.services.pricing_service import (
    calculate_order_pricing,
    get_effective_price_info,
)


class CartError(ValidationError):
    """Domain validation error for cart operations (REQ-ORDER-01)."""


def get_or_create_cart(user) -> Cart:
    cart, _ = Cart.objects.get_or_create(user=user)
    return cart


def add_course_to_cart(user, course_or_id: Union[Course, int]) -> tuple[CartItem, bool]:
    """
    REQ-ORDER-01: Add a published, unowned course to `user`'s cart.
    - Blocks unpublished or non-existent courses.
    - Blocks courses already owned by `user` (`Enrollment` exists).
    - Prevents duplicates (returns `(item, False)` if already in cart).
    """
    if isinstance(course_or_id, Course):
        course = course_or_id
    else:
        course = Course.objects.filter(pk=course_or_id).first()

    if course is None:
        raise CartError("Khóa học không tồn tại.")

    if course.status != Course.Status.PUBLISHED:
        raise CartError("Khóa học này chưa được xuất bản nên chưa thể thêm vào giỏ hàng.")

    if user_owns_course(user, course.pk):
        raise CartError("Bạn đã sở hữu khóa học này rồi.")

    with transaction.atomic():
        cart = get_or_create_cart(user)
        item, created = CartItem.objects.get_or_create(cart=cart, course=course)
        return item, created


def remove_course_from_cart(user, course_id: int) -> bool:
    """REQ-ORDER-01: Remove a course strictly from `user`'s own cart."""
    deleted_count, _ = CartItem.objects.filter(
        cart__user=user,
        course_id=course_id,
    ).delete()
    return deleted_count > 0


def clear_cart(user) -> int:
    """REQ-ORDER-01: Remove all items strictly from `user`'s own cart."""
    deleted_count, _ = CartItem.objects.filter(cart__user=user).delete()
    return deleted_count


def get_cart_summary(
    user,
    *,
    voucher=None,
    voucher_code: Optional[str] = None,
) -> dict:
    """Return cart items with live `get_effective_price` info and pricing breakdown."""
    cart = get_or_create_cart(user)
    cart_items = list(
        CartItem.objects.filter(cart=cart)
        .select_related("course")
        .order_by("added_at")
    )
    courses = [item.course for item in cart_items]
    pricing = calculate_order_pricing(
        user,
        courses,
        voucher=voucher,
        voucher_code=voucher_code,
    )
    item_rows = [
        {
            "item": item,
            "course": item.course,
            "price_info": get_effective_price_info(item.course),
        }
        for item in cart_items
    ]
    return {
        "cart": cart,
        "item_rows": item_rows,
        "courses": courses,
        "item_count": len(item_rows),
        "pricing": pricing,
    }
