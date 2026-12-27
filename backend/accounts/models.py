from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.db import models


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email là bắt buộc.")
        extra_fields.setdefault("role", User.Role.STUDENT)
        user = self.model(email=self.normalize_email(email).lower(), **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("role", User.Role.ADMIN)
        if extra_fields.get("is_staff") is not True or extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser phải có is_staff và is_superuser.")
        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Quản trị viên"
        INSTRUCTOR = "instructor", "Giảng viên thỉnh giảng"
        STUDENT = "student", "Học viên (nhân viên công ty)"

    username = None
    email = models.EmailField("email", unique=True)
    phone = models.CharField("số điện thoại", max_length=20, blank=True)
    avatar = models.FileField("ảnh đại diện", upload_to="avatars/", blank=True)
    role = models.CharField(
        "vai trò",
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
        db_index=True,
    )
    google_sub = models.CharField(
        "Google subject ID",
        max_length=255,
        blank=True,
        null=True,
        unique=True,
    )

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []
    objects = UserManager()

    @property
    def display_name(self) -> str:
        return self.get_full_name().strip() or self.email

    @property
    def is_admin_role(self) -> bool:
        return self.role == self.Role.ADMIN

    @property
    def is_instructor_role(self) -> bool:
        return self.role == self.Role.INSTRUCTOR

    @property
    def is_student_role(self) -> bool:
        return self.role == self.Role.STUDENT

    def __str__(self):
        return self.email


class Department(models.Model):
    code = models.CharField("mã phòng ban", max_length=30, unique=True)
    name = models.CharField("tên phòng ban", max_length=150, unique=True)
    description = models.TextField("mô tả", blank=True)

    class Meta:
        verbose_name = "phòng ban"
        verbose_name_plural = "phòng ban"
        ordering = ["name"]

    def __str__(self):
        return f"{self.code} - {self.name}"


class Position(models.Model):
    code = models.CharField("mã chức vụ", max_length=30, unique=True)
    name = models.CharField("tên chức vụ", max_length=150, unique=True)
    description = models.TextField("mô tả", blank=True)

    class Meta:
        verbose_name = "chức vụ"
        verbose_name_plural = "chức vụ"
        ordering = ["name"]

    def __str__(self):
        return self.name


class StudentProfile(models.Model):
    """Hồ sơ Học viên (nhân viên/cán bộ nội bộ trong công ty theo DEC-007)."""

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="student_profile",
        verbose_name="tài khoản",
    )
    employee_code = models.CharField(
        "mã nhân viên",
        max_length=50,
        unique=True,
        null=True,
        blank=True,
    )
    department = models.ForeignKey(
        Department,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="students",
        verbose_name="phòng ban",
    )
    position = models.ForeignKey(
        Position,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="students",
        verbose_name="chức vụ",
    )
    work_unit = models.CharField("đơn vị / lớp đào tạo", max_length=150, blank=True)
    joined_company_date = models.DateField("ngày vào công ty", null=True, blank=True)

    class Meta:
        verbose_name = "hồ sơ học viên (nhân viên công ty)"
        verbose_name_plural = "hồ sơ học viên (nhân viên công ty)"

    def __str__(self):
        return f"Học viên: {self.user.display_name}"


class InstructorProfile(models.Model):
    """Hồ sơ Giảng viên thỉnh giảng do công ty mời về dạy (theo DEC-007)."""

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="instructor_profile",
        verbose_name="tài khoản",
    )
    instructor_code = models.CharField(
        "mã giảng viên thỉnh giảng",
        max_length=50,
        unique=True,
        null=True,
        blank=True,
    )
    degree = models.CharField("bằng cấp", max_length=120, blank=True)
    qualification = models.CharField("trình độ / chức danh", max_length=150, blank=True)
    certificates = models.TextField("chứng chỉ chuyên môn / sư phạm", blank=True)
    specialty = models.CharField("chuyên ngành / lĩnh vực giảng dạy", max_length=200, blank=True)
    years_of_experience = models.PositiveSmallIntegerField("số năm kinh nghiệm", default=0)
    organization = models.CharField("đơn vị công tác gốc", max_length=200, blank=True)
    bio = models.TextField("tiểu sử & thông tin giới thiệu", blank=True)
    portfolio_url = models.URLField("liên kết hồ sơ / LinkedIn", blank=True)
    is_verified = models.BooleanField("đã xác minh hồ sơ thỉnh giảng", default=False)

    class Meta:
        verbose_name = "hồ sơ giảng viên thỉnh giảng"
        verbose_name_plural = "hồ sơ giảng viên thỉnh giảng"

    def __str__(self):
        return f"Giảng viên thỉnh giảng: {self.user.display_name}"
