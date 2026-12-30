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


def ensure_enrollments_for_order(order) -> int:
    """
    Idempotently grant `learning.Enrollment` for every course in a paid `Order`.
    Supports `settings.LEARNHUB_ENROLLMENT_GRANTER` hook and auto-connects to
    `learning.Enrollment` once the `learning` app is installed.
    """
    if order is None:
        return 0

    granter = getattr(settings, "LEARNHUB_ENROLLMENT_GRANTER", None)
    if callable(granter):
        return int(granter(order) or 0)

    enrollment_model = _get_enrollment_model()
    if enrollment_model is None:
        return 0

    field_names = {f.name for f in enrollment_model._meta.get_fields()}
    has_is_active = "is_active" in field_names
    defaults = {"is_active": True} if has_is_active else {}

    granted_count = 0
    for item in order.items.all():
        enrollment, created = enrollment_model.objects.get_or_create(
            user=order.user,
            course_id=item.course_id,
            defaults=defaults,
        )
        if created:
            granted_count += 1
        elif has_is_active and not getattr(enrollment, "is_active", True):
            enrollment.is_active = True
            update_fields = ["is_active"]
            if "updated_at" in field_names:
                update_fields.append("updated_at")
            enrollment.save(update_fields=update_fields)
            granted_count += 1
    return granted_count

