import secrets

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import (
    PasswordResetCompleteView,
    PasswordResetConfirmView,
    PasswordResetDoneView,
    PasswordResetView,
)
from django.core.exceptions import ValidationError
from django.db.models import Q
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .decorators import role_required
from .forms import (
    AdminCreateUserForm,
    DepartmentForm,
    InstructorProfileForm,
    LearnHubPasswordResetForm,
    LearnHubSetPasswordForm,
    LoginForm,
    PositionForm,
    StudentProfileForm,
    UserProfileForm,
)
from .models import Department, Position, User
from .oauth import (
    GoogleOAuthError,
    build_google_authorize_url,
    exchange_code_for_userinfo,
    is_google_oauth_configured,
)
from .services import (
    AccountLockedError,
    AuthenticationFailed,
    admin_create_user,
    admin_update_user,
    authenticate_user,
    ensure_role_profile,
    get_role_redirect_url,
    resolve_google_oauth_user,
    update_user_profile,
)


def _safe_next_url(request, candidate: str | None) -> str | None:
    if candidate and url_has_allowed_host_and_scheme(
        candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return candidate
    return None


def register_disabled_view(request):
    """Chặn tự đăng ký công khai: chỉ Quản trị viên được phép cấp tài khoản mới."""
    return render(
        request,
        "403.html",
        {
            "message": (
                "Học viên không được tự tạo tài khoản. "
                "Vui lòng liên hệ Quản trị viên để được cấp tài khoản và phân quyền học tập."
            )
        },
        status=403,
    )


def login_view(request):
    if request.user.is_authenticated:
        return redirect(get_role_redirect_url(request.user))

    next_url = request.GET.get("next") or request.POST.get("next") or ""
    form = LoginForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        try:
            user = authenticate_user(
                form.cleaned_data["email"],
                form.cleaned_data["password"],
            )
        except (AuthenticationFailed, AccountLockedError) as exc:
            form.add_error(None, str(exc))
        else:
            login(request, user)
            messages.success(request, f"Chào mừng {user.display_name} quay lại LearnHub.")
            safe_next = _safe_next_url(request, next_url)
            return redirect(safe_next or get_role_redirect_url(user))

    return render(
        request,
        "accounts/login.html",
        {
            "form": form,
            "next": next_url,
            "google_oauth_enabled": is_google_oauth_configured(),
        },
    )


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "Bạn đã đăng xuất khỏi hệ thống.")
    return redirect("accounts:login")


class LearnHubPasswordResetView(PasswordResetView):
    form_class = LearnHubPasswordResetForm
    template_name = "accounts/password_reset_form.html"
    email_template_name = "accounts/password_reset_email.txt"
    subject_template_name = "accounts/password_reset_subject.txt"
    success_url = reverse_lazy("accounts:password_reset_done")


class LearnHubPasswordResetDoneView(PasswordResetDoneView):
    template_name = "accounts/password_reset_done.html"


class LearnHubPasswordResetConfirmView(PasswordResetConfirmView):
    form_class = LearnHubSetPasswordForm
    template_name = "accounts/password_reset_confirm.html"
    success_url = reverse_lazy("accounts:password_reset_complete")


class LearnHubPasswordResetCompleteView(PasswordResetCompleteView):
    template_name = "accounts/password_reset_complete.html"


def google_oauth_start(request):
    if not is_google_oauth_configured():
        messages.error(
            request,
            "Đăng nhập Google chưa được cấu hình (thiếu GOOGLE_OAUTH_CLIENT_ID/SECRET).",
        )
        return redirect("accounts:login")
    state = secrets.token_urlsafe(24)
    request.session["google_oauth_state"] = state
    return redirect(build_google_authorize_url(state))


def google_oauth_callback(request):
    expected_state = request.session.pop("google_oauth_state", None)
    returned_state = request.GET.get("state")
    if not expected_state or returned_state != expected_state:
        messages.error(request, "Phiên xác thực Google không hợp lệ hoặc đã hết hạn.")
        return redirect("accounts:login")

    if request.GET.get("error"):
        messages.error(request, "Bạn đã hủy hoặc không thể đăng nhập bằng Google.")
        return redirect("accounts:login")

    try:
        userinfo = exchange_code_for_userinfo(request.GET.get("code", ""))
        user, _ = resolve_google_oauth_user(
            email=userinfo.get("email", ""),
            google_sub=userinfo.get("sub", ""),
            first_name=userinfo.get("given_name", ""),
            last_name=userinfo.get("family_name", ""),
        )
    except (GoogleOAuthError, AccountLockedError, ValidationError) as exc:
        messages.error(request, str(exc))
        return redirect("accounts:login")

    login(request, user)
    messages.success(request, f"Đã đăng nhập bằng Google ({user.email}).")
    return redirect(get_role_redirect_url(user))


@login_required
def profile_view(request):
    user = request.user
    role_profile = ensure_role_profile(user)
    user_form = UserProfileForm(request.POST or None, request.FILES or None, instance=user)

    student_form = None
    instructor_form = None
    if user.role == User.Role.STUDENT:
        student_form = StudentProfileForm(request.POST or None, instance=role_profile)
    elif user.role == User.Role.INSTRUCTOR:
        instructor_form = InstructorProfileForm(request.POST or None, instance=role_profile)

    if request.method == "POST":
        extra_valid = True
        if student_form is not None:
            extra_valid = student_form.is_valid()
        elif instructor_form is not None:
            extra_valid = instructor_form.is_valid()

        if user_form.is_valid() and extra_valid:
            try:
                update_user_profile(
                    user,
                    first_name=user_form.cleaned_data["first_name"],
                    last_name=user_form.cleaned_data["last_name"],
                    phone=user_form.cleaned_data["phone"],
                    avatar=request.FILES.get("avatar"),
                    student_data=student_form.cleaned_data if student_form is not None else None,
                    instructor_data=(
                        instructor_form.cleaned_data if instructor_form is not None else None
                    ),
                )
            except ValidationError as exc:
                user_form.add_error("avatar", exc.messages[0])
            else:
                messages.success(request, "Cập nhật hồ sơ thành công.")
                return redirect("accounts:profile")

    return render(
        request,
        "accounts/profile.html",
        {
            "user_form": user_form,
            "student_form": student_form,
            "instructor_form": instructor_form,
            "role_profile": role_profile,
        },
    )


@role_required(User.Role.ADMIN)
def admin_user_list_view(request):
    query = request.GET.get("q", "").strip()
    role_filter = request.GET.get("role", "").strip()
    status_filter = request.GET.get("status", "").strip()

    users = User.objects.select_related(
        "student_profile__department",
        "student_profile__position",
        "instructor_profile",
    ).order_by("-date_joined")

    if query:
        users = users.filter(
            Q(email__icontains=query)
            | Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(student_profile__employee_code__icontains=query)
            | Q(instructor_profile__instructor_code__icontains=query)
        )
    if role_filter in {choice[0] for choice in User.Role.choices}:
        users = users.filter(role=role_filter)
    if status_filter == "active":
        users = users.filter(is_active=True)
    elif status_filter == "locked":
        users = users.filter(is_active=False)

    return render(
        request,
        "accounts/admin_user_list.html",
        {
            "users": users,
            "role_choices": User.Role.choices,
            "query": query,
            "role_filter": role_filter,
            "status_filter": status_filter,
            "departments": Department.objects.all(),
            "positions": Position.objects.all(),
            "create_user_form": AdminCreateUserForm(),
            "department_form": DepartmentForm(),
            "position_form": PositionForm(),
        },
    )


@role_required(User.Role.ADMIN)
@require_POST
def admin_user_create_view(request):
    form = AdminCreateUserForm(request.POST)
    if form.is_valid():
        try:
            created_user = admin_create_user(
                request.user,
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                phone=form.cleaned_data["phone"],
                role=form.cleaned_data["role"],
                employee_code=form.cleaned_data["employee_code"],
                department=form.cleaned_data["department"],
                position=form.cleaned_data["position"],
                degree=form.cleaned_data["degree"],
                specialty=form.cleaned_data["specialty"],
            )
        except ValidationError as exc:
            messages.error(request, exc.messages[0])
        else:
            messages.success(
                request,
                f"Đã cấp tài khoản mới {created_user.email} ({created_user.get_role_display()}).",
            )
    else:
        first_err = next(iter(form.errors.values()))[0]
        messages.error(request, f"Không thể cấp tài khoản: {first_err}")
    return redirect("accounts:admin_user_list")


@role_required(User.Role.ADMIN)
@require_POST
def admin_user_update_view(request, user_id: int):
    target_user = get_object_or_404(User, pk=user_id)
    new_role = request.POST.get("role") or None
    action = request.POST.get("action", "")
    is_active = None
    if action == "lock":
        is_active = False
    elif action == "unlock":
        is_active = True

    is_verified = None
    if "is_verified" in request.POST:
        is_verified = request.POST.get("is_verified") == "true"

    update_org = "department_id" in request.POST or "position_id" in request.POST
    dept = None
    pos = None
    if update_org:
        dept_id = (request.POST.get("department_id") or "").strip()
        pos_id = (request.POST.get("position_id") or "").strip()
        if dept_id.isdigit():
            dept = Department.objects.filter(pk=int(dept_id)).first()
        if pos_id.isdigit():
            pos = Position.objects.filter(pk=int(pos_id)).first()

    try:
        admin_update_user(
            request.user,
            target_user,
            role=new_role,
            is_active=is_active,
            is_verified=is_verified,
            department=dept,
            position=pos,
            update_org=update_org,
        )
    except ValidationError as exc:
        messages.error(request, exc.messages[0])
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return HttpResponseBadRequest(exc.messages[0])
    else:
        messages.success(request, f"Đã cập nhật phân quyền & hồ sơ cho {target_user.email}.")

    return redirect("accounts:admin_user_list")


@role_required(User.Role.ADMIN)
@require_POST
def admin_department_create_view(request):
    form = DepartmentForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Đã thêm phòng ban mới.")
    else:
        messages.error(request, "Không thể tạo phòng ban. Vui lòng kiểm tra mã và tên không trùng.")
    return redirect("accounts:admin_user_list")


@role_required(User.Role.ADMIN)
@require_POST
def admin_position_create_view(request):
    form = PositionForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(request, "Đã thêm chức vụ mới.")
    else:
        messages.error(request, "Không thể tạo chức vụ. Vui lòng kiểm tra mã và tên không trùng.")
    return redirect("accounts:admin_user_list")


def custom_403_view(request, exception=None):
    return render(request, "403.html", {"message": str(exception or "")}, status=403)


def custom_404_view(request, exception=None):
    return render(request, "404.html", status=404)
