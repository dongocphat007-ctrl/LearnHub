from datetime import timedelta
from decimal import Decimal
import secrets

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.db import transaction
from django.utils import timezone

from courses.models import Course
from orders.models import GiftCode, Order, OrderItem
from orders.services.enrollment_adapter import grant_course_enrollment, user_owns_course
from orders.services.order_service import generate_order_code
from orders.services.pricing_service import calculate_order_pricing, get_effective_price


class GiftCodeError(ValidationError):
    """Domain validation error for GiftCode purchase or redemption (REQ-ORDER-07)."""


def _generate_unique_gift_code(length: int = 10) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    for _ in range(30):
        candidate = f"GIFT{''.join(secrets.choice(alphabet) for _ in range(length))}"
        if not GiftCode.objects.filter(code=candidate).exists():
            return candidate
    raise GiftCodeError("Không thể sinh mã nhận quà duy nhất, vui lòng thử lại.")


def create_gift_order(
    purchaser,
    course: Course,
    recipient_email: str,
    *,
    note: str = "",
    at=None,
) -> tuple[Order, GiftCode]:
    """
    REQ-ORDER-07: Create a pending gift Order + pending GiftCode for `recipient_email`.
    Unredeemed/unpaid gift codes NEVER grant Enrollment.
    """
    if course is None or course.status != Course.Status.PUBLISHED:
        raise GiftCodeError("Khóa học tặng không tồn tại hoặc chưa được xuất bản.")

    normalized_email = (recipient_email or "").strip().lower()
    if not normalized_email:
        raise GiftCodeError("Vui lòng nhập email người nhận quà.")
    try:
        validate_email(normalized_email)
    except ValidationError as exc:
        raise GiftCodeError("Email người nhận quà không hợp lệ.") from exc

    now = at or timezone.now()

    with transaction.atomic():
        pricing = calculate_order_pricing(purchaser, [course], at=now)
        order = Order.objects.create(
            order_code=generate_order_code(now),
            user=purchaser,
            status=Order.Status.PENDING,
            subtotal_amount=pricing.subtotal_amount,
            edu_discount_amount=pricing.edu_discount_amount,
            total_amount=pricing.total_amount,
            expires_at=now + timedelta(minutes=30),
        )
        unit_price = get_effective_price(course, at=now)
        OrderItem.objects.create(
            order=order,
            course=course,
            course_title_snapshot=course.title,
            original_price_snapshot=Decimal(course.price),
            unit_price_snapshot=unit_price,
        )
        gift = GiftCode.objects.create(
            code=_generate_unique_gift_code(),
            order=order,
            course=course,
            purchaser=purchaser,
            recipient_email=normalized_email,
            status=GiftCode.Status.PENDING_PAYMENT,
            note=(note or "").strip(),
        )
        return order, gift


def activate_gift_codes_for_order(order: Order) -> list[GiftCode]:
    """
    REQ-ORDER-07: Triggered on `order_paid`. Activates pending gift codes for the order
    and sends the gift code to `recipient_email` (best-effort). Does NOT grant Enrollment yet.
    """
    if order is None or order.status != Order.Status.PAID:
        return []

    now = timezone.now()
    activated: list[GiftCode] = []

    with transaction.atomic():
        gifts = list(
            GiftCode.objects.select_for_update()
            .select_related("course", "purchaser")
            .filter(order=order, status=GiftCode.Status.PENDING_PAYMENT)
        )
        for gift in gifts:
            gift.status = GiftCode.Status.ACTIVE
            gift.email_sent_at = now
            gift.save(update_fields=["status", "email_sent_at"])
            activated.append(gift)

    from_email = getattr(settings, "DEFAULT_FROM_EMAIL", "no-reply@learnhub.vn")
    for gift in activated:
        subject = f"[LearnHub] Bạn được tặng khóa học: {gift.course.title}"
        message = (
            f"Xin chào,\n\n"
            f"{gift.purchaser.email} vừa tặng bạn khóa học '{gift.course.title}' trên LearnHub.\n"
            f"Mã nhận quà của bạn là: {gift.code}\n"
            f"Hãy đăng nhập vào LearnHub và nhập mã này để kích hoạt quyền học (mã chỉ dùng 1 lần).\n"
        )
        if gift.note:
            message += f"\nLời nhắn: {gift.note}\n"
        send_mail(
            subject=subject,
            message=message,
            from_email=from_email,
            recipient_list=[gift.recipient_email],
            fail_silently=True,
        )

    return activated


def redeem_gift_code(user, code: str) -> GiftCode:
    """
    REQ-ORDER-07: Authenticated recipient redeems an ACTIVE GiftCode once inside
    transaction.atomic() + select_for_update(), granting `learning.Enrollment`.
    """
    normalized = (code or "").strip().upper()
    if not normalized:
        raise GiftCodeError("Vui lòng nhập mã nhận quà.")

    now = timezone.now()
    with transaction.atomic():
        gift = (
            GiftCode.objects.select_for_update()
            .select_related("course")
            .filter(code__iexact=normalized)
            .first()
        )
        if gift is None:
            raise GiftCodeError("Mã nhận quà không tồn tại.")

        if gift.status == GiftCode.Status.PENDING_PAYMENT:
            raise GiftCodeError("Mã nhận quà này chưa được thanh toán nên chưa thể kích hoạt.")
        if gift.status == GiftCode.Status.REDEEMED:
            raise GiftCodeError("Mã nhận quà này đã được sử dụng.")
        if gift.status != GiftCode.Status.ACTIVE:
            raise GiftCodeError("Mã nhận quà không còn hiệu lực.")

        if user_owns_course(user, gift.course_id):
            raise GiftCodeError("Bạn đã sở hữu khóa học này rồi.")

        gift.status = GiftCode.Status.REDEEMED
        gift.recipient_user = user
        gift.redeemed_at = now
        gift.save(update_fields=["status", "recipient_user", "redeemed_at"])

        grant_course_enrollment(user, gift.course_id)
        return gift
