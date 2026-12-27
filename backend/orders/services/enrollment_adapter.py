from django.apps import apps
from django.conf import settings


def _get_enrollment_model():
    if not apps.is_installed("learning"):
        return None
    try:
        return apps.get_model("learning", "Enrollment")
    except LookupError:
        return None


def user_owns_course(user, course_id: int) -> bool:
    """
    Check whether `user` already owns `course_id` via `learning.Enrollment` (Trang).
    Uses a pluggable hook (`settings.LEARNHUB_ENROLLMENT_CHECKER`) if configured,
    otherwise queries `learning.Enrollment` when the `learning` app is installed.
    """
    if user is None or not getattr(user, "is_authenticated", False):
        return False

    checker = getattr(settings, "LEARNHUB_ENROLLMENT_CHECKER", None)
    if callable(checker):
        return bool(checker(user, course_id))

    enrollment_model = _get_enrollment_model()
    if enrollment_model is None:
        return False

    filters = {"user": user, "course_id": course_id}
    field_names = {f.name for f in enrollment_model._meta.get_fields()}
    if "is_active" in field_names:
        filters["is_active"] = True
    return enrollment_model.objects.filter(**filters).exists()


def grant_course_enrollment(user, course_id: int) -> bool:
    """
    Idempotently grant `learning.Enrollment` for a single `(user, course_id)` pair
    (used by GiftCode redemption in REQ-ORDER-07).
    """
    if user is None or not course_id:
        return False

    single_granter = getattr(settings, "LEARNHUB_SINGLE_ENROLLMENT_GRANTER", None)
    if callable(single_granter):
        return bool(single_granter(user, course_id))

    enrollment_model = _get_enrollment_model()
    if enrollment_model is None:
        return False

    _, created = enrollment_model.objects.get_or_create(
        user=user,
        course_id=course_id,
    )
    return created


def ensure_enrollments_for_order(order) -> int:
    """
    Idempotently grant `learning.Enrollment` for every course in a paid `Order`.
    IMPORTANT (REQ-ORDER-07): Gift orders (`order.gift_codes.exists()`) MUST NOT
    grant Enrollment until the recipient redeems the GiftCode.
    """
    if order is None:
        return 0

    if hasattr(order, "gift_codes") and order.gift_codes.exists():
        return 0

    granter = getattr(settings, "LEARNHUB_ENROLLMENT_GRANTER", None)
    if callable(granter):
        return int(granter(order) or 0)

    enrollment_model = _get_enrollment_model()
    if enrollment_model is None:
        return 0

    created_count = 0
    for item in order.items.all():
        _, created = enrollment_model.objects.get_or_create(
            user=order.user,
            course_id=item.course_id,
        )
        if created:
            created_count += 1
    return created_count
