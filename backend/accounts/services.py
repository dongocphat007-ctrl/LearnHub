from pathlib import Path

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.urls import reverse

from .models import Department, InstructorProfile, Position, StudentProfile, User

MAX_AVATAR_BYTES = 2 * 1024 * 1024  # 2 MB
ALLOWED_AVATAR_EXTENSIONS = {".jpg", ".jpeg", ".png"}
JPEG_MAGIC = b"\xff\xd8\xff"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


class AuthenticationFailed(Exception):
    """Raised when email or password is invalid (generic message, no user enumeration)."""


class AccountLockedError(Exception):
    """Raised when credentials match an inactive/locked account."""


def normalize_email(email: str) -> str:
    return User.objects.normalize_email((email or "").strip()).lower()


def ensure_role_profile(user: User):
    """Ensure the matching DEC-007 profile exists for student or instructor."""
    if user.role == User.Role.STUDENT:
        profile, _ = StudentProfile.objects.get_or_create(user=user)
        return profile
    if user.role == User.Role.INSTRUCTOR:
        profile, _ = InstructorProfile.objects.get_or_create(user=user)
        return profile
    return None


def get_role_redirect_url(user: User) -> str:
    if user.role == User.Role.ADMIN:
        return reverse("accounts:admin_user_list")
    if user.role == User.Role.INSTRUCTOR:
        return reverse("accounts:profile")
    return reverse("ui:home")


def authenticate_user(email: str, password: str) -> User:
    normalized = normalize_email(email)
    user = User.objects.filter(email__iexact=normalized).first()
    if user is None or not user.check_password(password or ""):
        raise AuthenticationFailed("Email hoặc mật khẩu không đúng.")
    if not user.is_active:
        raise AccountLockedError("Tài khoản của bạn đang bị khóa. Vui lòng liên hệ quản trị viên.")
    return user


def validate_avatar_upload(uploaded_file):
    if not uploaded_file:
        return uploaded_file
    ext = Path(uploaded_file.name).suffix.lower()
    if ext not in ALLOWED_AVATAR_EXTENSIONS:
        raise ValidationError("Ảnh đại diện chỉ chấp nhận định dạng JPG hoặc PNG.")
    if uploaded_file.size > MAX_AVATAR_BYTES:
        raise ValidationError("Ảnh đại diện không được vượt quá 2 MB.")
    pos = uploaded_file.tell() if hasattr(uploaded_file, "tell") else 0
    header = uploaded_file.read(8)
    if hasattr(uploaded_file, "seek"):
        uploaded_file.seek(pos)
    is_valid_jpeg = ext in {".jpg", ".jpeg"} and header.startswith(JPEG_MAGIC)
    is_valid_png = ext == ".png" and header.startswith(PNG_MAGIC)
    if not (is_valid_jpeg or is_valid_png):
        raise ValidationError("Tệp ảnh đại diện không phải định dạng JPG hoặc PNG hợp lệ.")
    return uploaded_file


@transaction.atomic
def update_user_profile(
    user: User,
    *,
    first_name: str,
    last_name: str,
    phone: str = "",
    avatar=None,
    student_data: dict | None = None,
    instructor_data: dict | None = None,
) -> User:
    """Update user profile without ever allowing email or role changes (REQ-AUTH-06)."""
    user.first_name = (first_name or "").strip()
    user.last_name = (last_name or "").strip()
    user.phone = (phone or "").strip()
    update_fields = ["first_name", "last_name", "phone"]
    if avatar:
        validate_avatar_upload(avatar)
        user.avatar = avatar
        update_fields.append("avatar")
    user.save(update_fields=update_fields)

    if user.role == User.Role.STUDENT and student_data is not None:
        profile, _ = StudentProfile.objects.get_or_create(user=user)
        employee_code = (student_data.get("employee_code") or "").strip() or None
        profile.employee_code = employee_code
        profile.department = student_data.get("department")
        profile.position = student_data.get("position")
        profile.work_unit = (student_data.get("work_unit") or "").strip()
        profile.joined_company_date = student_data.get("joined_company_date")
        profile.save()
    elif user.role == User.Role.INSTRUCTOR and instructor_data is not None:
        profile, _ = InstructorProfile.objects.get_or_create(user=user)
        instructor_code = (instructor_data.get("instructor_code") or "").strip() or None
        profile.instructor_code = instructor_code
        profile.degree = (instructor_data.get("degree") or "").strip()
        profile.qualification = (instructor_data.get("qualification") or "").strip()
        profile.certificates = (instructor_data.get("certificates") or "").strip()
        profile.specialty = (instructor_data.get("specialty") or "").strip()
        profile.years_of_experience = instructor_data.get("years_of_experience") or 0
        profile.organization = (instructor_data.get("organization") or "").strip()
        profile.bio = (instructor_data.get("bio") or "").strip()
        profile.portfolio_url = (instructor_data.get("portfolio_url") or "").strip()
        profile.save()
    return user


@transaction.atomic
def admin_create_user(
    actor: User,
    *,
    email: str,
    password: str,
    first_name: str = "",
    last_name: str = "",
    phone: str = "",
    role: str = User.Role.STUDENT,
    employee_code: str = "",
    department: Department | None = None,
    position: Position | None = None,
    degree: str = "",
    specialty: str = "",
) -> User:
    """Only Admin can provision new accounts and assign initial role/department/position."""
    if not (actor.is_authenticated and actor.is_active and actor.role == User.Role.ADMIN):
        raise PermissionDenied("Chỉ quản trị viên mới có quyền cấp tài khoản mới.")

    normalized = normalize_email(email)
    if not normalized:
        raise ValidationError("Email là bắt buộc.")
    if User.objects.filter(email__iexact=normalized).exists():
        raise ValidationError("Email này đã tồn tại trong hệ thống.")
    if not password or len(password) < 8:
        raise ValidationError("Mật khẩu cấp ban đầu phải có tối thiểu 8 ký tự.")

    valid_roles = {choice[0] for choice in User.Role.choices}
    if role not in valid_roles:
        raise ValidationError("Vai trò không hợp lệ.")

    cleaned_emp_code = (employee_code or "").strip() or None
    if cleaned_emp_code and StudentProfile.objects.filter(employee_code__iexact=cleaned_emp_code).exists():
        raise ValidationError("Mã nhân viên này đã tồn tại trong hệ thống.")

    user = User.objects.create_user(
        email=normalized,
        password=password,
        first_name=(first_name or "").strip(),
        last_name=(last_name or "").strip(),
        phone=(phone or "").strip(),
        role=role,
        is_staff=(role == User.Role.ADMIN),
    )

    if role == User.Role.STUDENT or department is not None or position is not None or cleaned_emp_code:
        profile, _ = StudentProfile.objects.get_or_create(user=user)
        profile.employee_code = cleaned_emp_code
        profile.department = department
        profile.position = position
        profile.save()

    if role == User.Role.INSTRUCTOR:
        inst_profile, _ = InstructorProfile.objects.get_or_create(user=user)
        inst_profile.degree = (degree or "").strip()
        inst_profile.specialty = (specialty or "").strip()
        inst_profile.is_verified = True
        inst_profile.save()

    return user


@transaction.atomic
def admin_update_user(
    actor: User,
    target_user: User,
    *,
    role: str | None = None,
    is_active: bool | None = None,
    is_verified: bool | None = None,
    department: Department | None = None,
    position: Position | None = None,
    update_org: bool = False,
) -> User:
    """Admin user role, lock/unlock, instructor verify, and company promotion/position update."""
    if not (actor.is_authenticated and actor.is_active and actor.role == User.Role.ADMIN):
        raise PermissionDenied("Chỉ quản trị viên mới có quyền thực hiện thao tác này.")

    valid_roles = {choice[0] for choice in User.Role.choices}
    if role is not None and role not in valid_roles:
        raise ValidationError("Vai trò không hợp lệ.")

    if actor.pk == target_user.pk:
        if is_active is False:
            raise ValidationError("Quản trị viên không thể tự khóa tài khoản của chính mình.")
        if role is not None and role != User.Role.ADMIN:
            raise ValidationError("Quản trị viên không thể tự hạ quyền của chính mình.")

    update_fields = []
    if role is not None and target_user.role != role:
        target_user.role = role
        update_fields.append("role")
    if is_active is not None and target_user.is_active != is_active:
        target_user.is_active = is_active
        update_fields.append("is_active")

    if update_fields:
        target_user.save(update_fields=update_fields)

    profile = ensure_role_profile(target_user)
    if update_org and target_user.role == User.Role.STUDENT:
        student_profile, _ = StudentProfile.objects.get_or_create(user=target_user)
        student_profile.department = department
        student_profile.position = position
        student_profile.save(update_fields=["department", "position"])

    if (
        is_verified is not None
        and target_user.role == User.Role.INSTRUCTOR
        and isinstance(profile, InstructorProfile)
    ):
        profile.is_verified = bool(is_verified)
        profile.save(update_fields=["is_verified"])

    return target_user


@transaction.atomic
def resolve_google_oauth_user(
    *,
    email: str,
    google_sub: str,
    first_name: str = "",
    last_name: str = "",
) -> tuple[User, bool]:
    """Link & sign in existing Admin-provisioned user only (no public self-signup)."""
    normalized = normalize_email(email)
    if not normalized or not google_sub:
        raise ValidationError("Thông tin tài khoản Google không hợp lệ.")

    user = User.objects.filter(google_sub=google_sub).first()
    if user is None:
        user = User.objects.filter(email__iexact=normalized).first()

    if user is None:
        raise ValidationError(
            "Tài khoản chưa được Quản trị viên cấp trong hệ thống. "
            "Học viên không thể tự tạo tài khoản mới."
        )

    if not user.is_active:
        raise AccountLockedError(
            "Tài khoản của bạn đang bị khóa. Vui lòng liên hệ quản trị viên."
        )
    if not user.google_sub:
        user.google_sub = google_sub
        user.save(update_fields=["google_sub"])
    ensure_role_profile(user)
    return user, False
