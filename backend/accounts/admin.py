from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Department, InstructorProfile, Position, StudentProfile, User


class StudentProfileInline(admin.StackedInline):
    model = StudentProfile
    extra = 0
    can_delete = False


class InstructorProfileInline(admin.StackedInline):
    model = InstructorProfile
    extra = 0
    can_delete = False


@admin.register(User)
class LearnHubUserAdmin(UserAdmin):
    ordering = ("email",)
    list_display = ("email", "first_name", "last_name", "phone", "role", "is_active", "is_staff")
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("email", "first_name", "last_name", "phone")
    inlines = [StudentProfileInline, InstructorProfileInline]
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Thông tin cá nhân", {"fields": ("first_name", "last_name", "phone", "avatar", "role", "google_sub")}),
        ("Quyền", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Ngày", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": ("email", "password1", "password2", "role")}),
    )


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("code", "name")
    search_fields = ("code", "name")


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ("code", "name")
    search_fields = ("code", "name")


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "employee_code", "department", "position", "work_unit")
    list_filter = ("department", "position")
    search_fields = ("user__email", "user__first_name", "user__last_name", "employee_code")


@admin.register(InstructorProfile)
class InstructorProfileAdmin(admin.ModelAdmin):
    list_display = (
        "user",
        "instructor_code",
        "degree",
        "qualification",
        "specialty",
        "years_of_experience",
        "is_verified",
    )
    list_filter = ("is_verified", "degree")
    search_fields = ("user__email", "user__first_name", "user__last_name", "instructor_code", "specialty")
