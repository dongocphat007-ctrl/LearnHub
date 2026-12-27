from django import forms
from django.contrib.auth.forms import PasswordResetForm, SetPasswordForm, UserCreationForm

from .models import Department, InstructorProfile, Position, StudentProfile, User
from .services import ensure_role_profile, normalize_email, validate_avatar_upload

INPUT_CLASSES = (
    "w-full px-3.5 py-2.5 rounded-md border border-border-subtle bg-surface "
    "text-main text-sm outline-none transition-fast focus:border-primary "
    "focus:ring-2 focus:ring-primary-glow placeholder:text-muted"
)


def _apply_input_classes(form: forms.BaseForm) -> None:
    for field in form.fields.values():
        existing = field.widget.attrs.get("class", "")
        field.widget.attrs["class"] = f"{existing} {INPUT_CLASSES}".strip()


class RegisterForm(UserCreationForm):
    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        required=False,
        label="Phòng ban (tùy chọn)",
        empty_label="-- Chọn phòng ban --",
    )
    position = forms.ModelChoiceField(
        queryset=Position.objects.all(),
        required=False,
        label="Chức vụ (tùy chọn)",
        empty_label="-- Chọn chức vụ --",
    )
    employee_code = forms.CharField(
        max_length=50,
        required=False,
        label="Mã nhân viên (tùy chọn)",
    )

    class Meta:
        model = User
        fields = ("email", "first_name", "last_name", "phone")
        labels = {
            "email": "Email",
            "first_name": "Tên",
            "last_name": "Họ",
            "phone": "Số điện thoại",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_classes(self)
        self.fields["password1"].label = "Mật khẩu"
        self.fields["password2"].label = "Nhập lại mật khẩu"

    def clean_email(self):
        email = normalize_email(self.cleaned_data["email"])
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email này đã được đăng ký.")
        return email

    def clean_employee_code(self):
        code = (self.cleaned_data.get("employee_code") or "").strip()
        if code and StudentProfile.objects.filter(employee_code__iexact=code).exists():
            raise forms.ValidationError("Mã nhân viên này đã tồn tại trong hệ thống.")
        return code

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = normalize_email(user.email)
        user.role = User.Role.STUDENT
        if commit:
            user.save()
            profile = ensure_role_profile(user)
            if isinstance(profile, StudentProfile):
                code = self.cleaned_data.get("employee_code") or None
                profile.employee_code = code
                profile.department = self.cleaned_data.get("department")
                profile.position = self.cleaned_data.get("position")
                profile.save()
        return user


class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(label="Mật khẩu", widget=forms.PasswordInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_classes(self)


class LearnHubPasswordResetForm(PasswordResetForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["email"].label = "Email đã đăng ký"
        _apply_input_classes(self)


class LearnHubSetPasswordForm(SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["new_password1"].label = "Mật khẩu mới (tối thiểu 8 ký tự)"
        self.fields["new_password2"].label = "Nhập lại mật khẩu mới"
        _apply_input_classes(self)

    def clean_new_password1(self):
        password = self.cleaned_data.get("new_password1", "")
        if len(password) < 8:
            raise forms.ValidationError("Mật khẩu mới phải có tối thiểu 8 ký tự.")
        return password


class UserProfileForm(forms.ModelForm):
    """Profile base form: explicitly excludes email and role (REQ-AUTH-06)."""

    class Meta:
        model = User
        fields = ("first_name", "last_name", "phone", "avatar")
        labels = {
            "first_name": "Tên",
            "last_name": "Họ",
            "phone": "Số điện thoại",
            "avatar": "Ảnh đại diện (JPG/PNG, tối đa 2 MB)",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_classes(self)

    def clean_avatar(self):
        avatar = self.cleaned_data.get("avatar")
        if avatar and hasattr(avatar, "size") and hasattr(avatar, "read"):
            validate_avatar_upload(avatar)
        return avatar


class StudentProfileForm(forms.ModelForm):
    """Hồ sơ Học viên (nhân viên công ty — DEC-007)."""

    class Meta:
        model = StudentProfile
        fields = ("employee_code", "department", "position", "work_unit", "joined_company_date")
        labels = {
            "employee_code": "Mã nhân viên",
            "department": "Phòng ban",
            "position": "Chức vụ",
            "work_unit": "Đơn vị / lớp đào tạo",
            "joined_company_date": "Ngày vào công ty",
        }
        widgets = {
            "joined_company_date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_classes(self)

    def clean_employee_code(self):
        code = (self.cleaned_data.get("employee_code") or "").strip()
        if not code:
            return None
        qs = StudentProfile.objects.filter(employee_code__iexact=code)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("Mã nhân viên này đã được sử dụng.")
        return code


class InstructorProfileForm(forms.ModelForm):
    """Hồ sơ Giảng viên thỉnh giảng (DEC-007)."""

    class Meta:
        model = InstructorProfile
        fields = (
            "instructor_code",
            "degree",
            "qualification",
            "certificates",
            "specialty",
            "years_of_experience",
            "organization",
            "bio",
            "portfolio_url",
        )
        labels = {
            "instructor_code": "Mã giảng viên thỉnh giảng",
            "degree": "Bằng cấp (Cử nhân, Thạc sĩ, Tiến sĩ...)",
            "qualification": "Trình độ / Chức danh",
            "certificates": "Chứng chỉ chuyên môn / sư phạm",
            "specialty": "Chuyên ngành / Lĩnh vực giảng dạy",
            "years_of_experience": "Số năm kinh nghiệm",
            "organization": "Đơn vị công tác gốc",
            "bio": "Tiểu sử & thông tin giới thiệu",
            "portfolio_url": "Liên kết hồ sơ / LinkedIn",
        }
        widgets = {
            "certificates": forms.Textarea(attrs={"rows": 3}),
            "bio": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_classes(self)

    def clean_instructor_code(self):
        code = (self.cleaned_data.get("instructor_code") or "").strip()
        if not code:
            return None
        qs = InstructorProfile.objects.filter(instructor_code__iexact=code)
        if self.instance and self.instance.pk:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise forms.ValidationError("Mã giảng viên này đã được sử dụng.")
        return code


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ("code", "name", "description")
        labels = {"code": "Mã phòng ban", "name": "Tên phòng ban", "description": "Mô tả"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_classes(self)


class PositionForm(forms.ModelForm):
    class Meta:
        model = Position
        fields = ("code", "name", "description")
        labels = {"code": "Mã chức vụ", "name": "Tên chức vụ", "description": "Mô tả"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _apply_input_classes(self)
