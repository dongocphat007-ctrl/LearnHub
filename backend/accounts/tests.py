import tempfile
from unittest.mock import patch

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core import mail
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import RequestFactory, TestCase, override_settings
from django.urls import reverse

from accounts.models import Department, InstructorProfile, Position, StudentProfile
from accounts.views import custom_403_view, custom_404_view

User = get_user_model()

VALID_PNG_BYTES = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
    b"\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\nIDATx\x9cc`\x00\x00\x00\x02"
    b"\x00\x01\xe2!\xbc3\x00\x00\x00\x00IEND\xaeB`\x82"
)


class AccountRegistrationTests(TestCase):
    def test_public_register_is_blocked_with_403(self):
        resp_get = self.client.get(reverse("accounts:register"))
        self.assertEqual(resp_get.status_code, 403)
        self.assertContains(resp_get, "Học viên không được tự tạo tài khoản", status_code=403)

        resp_post = self.client.post(
            reverse("accounts:register"),
            {
                "email": "selfsignup@learnhub.vn",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertEqual(resp_post.status_code, 403)
        self.assertFalse(User.objects.filter(email="selfsignup@learnhub.vn").exists())

    def test_admin_can_provision_student_with_position_and_promote_position(self):
        admin = User.objects.create_user(
            email="boss.admin@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.ADMIN,
        )
        dept = Department.objects.create(code="IT", name="Phòng Công nghệ")
        pos_staff = Position.objects.create(code="DEV", name="Chuyên viên")
        pos_head = Position.objects.create(code="HEAD", name="Trưởng phòng")

        # Non-admin blocked from provisioning accounts
        student = User.objects.create_user(
            email="regular@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.STUDENT,
        )
        self.client.force_login(student)
        resp_forbidden = self.client.post(
            reverse("accounts:admin_user_create"),
            {"email": "blocked@learnhub.vn", "password": "StrongPass123!", "role": User.Role.STUDENT},
        )
        self.assertEqual(resp_forbidden.status_code, 403)
        self.assertFalse(User.objects.filter(email="blocked@learnhub.vn").exists())

        # Admin provisions new employee as student (e.g., Trưởng phòng assigned role student to learn)
        self.client.force_login(admin)
        resp_create = self.client.post(
            reverse("accounts:admin_user_create"),
            {
                "email": "NewUser@LearnHub.VN",
                "first_name": "Phát",
                "last_name": "Đỗ",
                "phone": "0901234567",
                "password": "StrongPass123!",
                "role": User.Role.STUDENT,
                "employee_code": "NV-001",
                "department": dept.pk,
                "position": pos_staff.pk,
            },
        )
        self.assertRedirects(resp_create, reverse("accounts:admin_user_list"))
        user = User.objects.get(email="newuser@learnhub.vn")
        self.assertEqual(user.role, User.Role.STUDENT)
        self.assertTrue(user.check_password("StrongPass123!"))
        self.assertEqual(user.student_profile.employee_code, "NV-001")
        self.assertEqual(user.student_profile.department, dept)
        self.assertEqual(user.student_profile.position, pos_staff)

        # Admin promotes position from Chuyên viên -> Trưởng phòng while keeping role student
        resp_promote = self.client.post(
            reverse("accounts:admin_user_update", args=[user.pk]),
            {
                "action": "save_role",
                "role": User.Role.STUDENT,
                "department_id": dept.pk,
                "position_id": pos_head.pk,
            },
        )
        self.assertRedirects(resp_promote, reverse("accounts:admin_user_list"))
        user.student_profile.refresh_from_db()
        self.assertEqual(user.student_profile.position, pos_head)

    def test_admin_create_rejects_duplicate_email_case_insensitive(self):
        admin = User.objects.create_user(
            email="admin.dup@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.ADMIN,
        )
        User.objects.create_user(email="dup@learnhub.vn", password="StrongPass123!")
        self.client.force_login(admin)
        response = self.client.post(
            reverse("accounts:admin_user_create"),
            {
                "email": "DUP@learnhub.vn",
                "first_name": "Test",
                "last_name": "User",
                "password": "StrongPass123!",
                "role": User.Role.STUDENT,
            },
            follow=True,
        )
        self.assertContains(response, "Email này đã tồn tại trong hệ thống.")
        self.assertEqual(User.objects.filter(email="dup@learnhub.vn").count(), 1)


class AuthLoginLogoutResetRoleTests(TestCase):
    def setUp(self):
        self.student = User.objects.create_user(
            email="student@learnhub.vn",
            password="StrongPass123!",
            first_name="An",
            role=User.Role.STUDENT,
        )
        self.instructor = User.objects.create_user(
            email="instructor@learnhub.vn",
            password="StrongPass123!",
            first_name="Thầy Minh",
            role=User.Role.INSTRUCTOR,
        )
        self.admin = User.objects.create_user(
            email="admin@learnhub.vn",
            password="StrongPass123!",
            first_name="Admin",
            role=User.Role.ADMIN,
        )
        self.locked = User.objects.create_user(
            email="locked@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.STUDENT,
            is_active=False,
        )

    def test_login_generic_error_without_email_enumeration(self):
        wrong_email = self.client.post(
            reverse("accounts:login"),
            {"email": "missing@learnhub.vn", "password": "StrongPass123!"},
        )
        wrong_pass = self.client.post(
            reverse("accounts:login"),
            {"email": "student@learnhub.vn", "password": "WrongPassword!"},
        )
        self.assertEqual(wrong_email.status_code, 200)
        self.assertEqual(wrong_pass.status_code, 200)
        self.assertContains(wrong_email, "Email hoặc mật khẩu không đúng.")
        self.assertContains(wrong_pass, "Email hoặc mật khẩu không đúng.")

    def test_locked_user_cannot_login(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"email": "locked@learnhub.vn", "password": "StrongPass123!"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Tài khoản của bạn đang bị khóa.")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login_redirects_by_role_and_blocks_open_redirect(self):
        resp_admin = self.client.post(
            reverse("accounts:login"),
            {"email": "admin@learnhub.vn", "password": "StrongPass123!"},
        )
        self.assertRedirects(resp_admin, reverse("accounts:admin_user_list"))
        self.client.post(reverse("accounts:logout"))

        resp_instructor = self.client.post(
            reverse("accounts:login"),
            {"email": "instructor@learnhub.vn", "password": "StrongPass123!"},
        )
        self.assertRedirects(resp_instructor, reverse("accounts:profile"))
        self.client.post(reverse("accounts:logout"))

        resp_student = self.client.post(
            reverse("accounts:login"),
            {
                "email": "student@learnhub.vn",
                "password": "StrongPass123!",
                "next": "https://evil.example.com/phish",
            },
        )
        self.assertRedirects(resp_student, reverse("ui:home"))

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_password_reset_timeout_single_use_and_min_length(self):
        self.assertEqual(settings.PASSWORD_RESET_TIMEOUT, 1800)

        resp = self.client.post(
            reverse("accounts:password_reset"),
            {"email": "student@learnhub.vn"},
        )
        self.assertRedirects(resp, reverse("accounts:password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        body = mail.outbox[0].body
        reset_path = next(
            line.split("://", 1)[1].split("/", 1)[1]
            for line in body.splitlines()
            if "/accounts/reset/" in line
        )
        reset_url = "/" + reset_path.strip()

        # First GET redirects to set-password token session URL
        confirm_page = self.client.get(reset_url, follow=True)
        self.assertEqual(confirm_page.status_code, 200)
        confirm_post_url = confirm_page.redirect_chain[-1][0]

        # Reject password shorter than 8 characters
        short_resp = self.client.post(
            confirm_post_url,
            {"new_password1": "Ab1234!", "new_password2": "Ab1234!"},
        )
        self.assertEqual(short_resp.status_code, 200)
        self.student.refresh_from_db()
        self.assertTrue(self.student.check_password("StrongPass123!"))

        # Valid reset succeeds
        ok_resp = self.client.post(
            confirm_post_url,
            {"new_password1": "NewStrongPass456!", "new_password2": "NewStrongPass456!"},
        )
        self.assertRedirects(ok_resp, reverse("accounts:password_reset_complete"))
        self.student.refresh_from_db()
        self.assertTrue(self.student.check_password("NewStrongPass456!"))

        # Reusing the exact same reset link immediately fails
        replay_resp = self.client.get(reset_url, follow=True)
        self.assertEqual(replay_resp.status_code, 200)
        self.assertContains(replay_resp, "Liên kết không còn hiệu lực")

    def test_role_required_redirects_anonymous_and_returns_403_for_wrong_role(self):
        anon_resp = self.client.get(reverse("accounts:admin_user_list"))
        self.assertRedirects(
            anon_resp,
            f"{reverse('accounts:login')}?next={reverse('accounts:admin_user_list')}",
        )

        self.client.force_login(self.student)
        forbidden_resp = self.client.get(reverse("accounts:admin_user_list"))
        self.assertEqual(forbidden_resp.status_code, 403)

    def test_custom_403_and_404_views_render_expected_statuses(self):
        factory = RequestFactory()
        req = factory.get("/missing-page/")
        req.user = self.student
        r403 = custom_403_view(req, exception="Thiếu quyền")
        r404 = custom_404_view(req)
        self.assertEqual(r403.status_code, 403)
        self.assertEqual(r404.status_code, 404)


class GoogleOAuthTests(TestCase):
    def test_google_oauth_unconfigured_falls_back_gracefully(self):
        with override_settings(GOOGLE_OAUTH_CLIENT_ID="", GOOGLE_OAUTH_CLIENT_SECRET=""):
            resp = self.client.get(reverse("accounts:google_login"), follow=True)
        self.assertRedirects(resp, reverse("accounts:login"))
        self.assertContains(resp, "chưa được cấu hình")

    @override_settings(
        GOOGLE_OAUTH_CLIENT_ID="test-client-id",
        GOOGLE_OAUTH_CLIENT_SECRET="test-client-secret",
    )
    def test_google_oauth_links_existing_creates_student_and_blocks_locked(self):
        existing = User.objects.create_user(
            email="existing@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.INSTRUCTOR,
        )
        locked = User.objects.create_user(
            email="locked@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.STUDENT,
            is_active=False,
        )

        # 1. Existing user linked by email preserving instructor role
        start1 = self.client.get(reverse("accounts:google_login"))
        self.assertEqual(start1.status_code, 302)
        self.assertIn("accounts.google.com/o/oauth2/v2/auth", start1["Location"])
        state1 = self.client.session["google_oauth_state"]
        with patch(
            "accounts.views.exchange_code_for_userinfo",
            return_value={
                "sub": "google-sub-1",
                "email": "EXISTING@learnhub.vn",
                "given_name": "Minh",
                "family_name": "Nguyễn",
            },
        ):
            resp = self.client.get(
                reverse("accounts:google_callback"),
                {"state": state1, "code": "code-1"},
            )
        self.assertRedirects(resp, reverse("accounts:profile"))
        existing.refresh_from_db()
        self.assertEqual(existing.google_sub, "google-sub-1")
        self.assertEqual(existing.role, User.Role.INSTRUCTOR)
        self.client.logout()

        # 2. Unprovisioned Google user is blocked (no public self-signup)
        self.client.get(reverse("accounts:google_login"))
        state2 = self.client.session["google_oauth_state"]
        with patch(
            "accounts.views.exchange_code_for_userinfo",
            return_value={
                "sub": "google-sub-2",
                "email": "newgoogle@learnhub.vn",
                "given_name": "Lan",
                "family_name": "Trần",
            },
        ):
            resp2 = self.client.get(
                reverse("accounts:google_callback"),
                {"state": state2, "code": "code-2"},
                follow=True,
            )
        self.assertRedirects(resp2, reverse("accounts:login"))
        self.assertContains(resp2, "Tài khoản chưa được Quản trị viên cấp")
        self.assertFalse(User.objects.filter(email="newgoogle@learnhub.vn").exists())

        # 3. Locked user blocked even via Google OAuth
        self.client.get(reverse("accounts:google_login"))
        state3 = self.client.session["google_oauth_state"]
        with patch(
            "accounts.views.exchange_code_for_userinfo",
            return_value={"sub": "google-sub-3", "email": locked.email},
        ):
            resp3 = self.client.get(
                reverse("accounts:google_callback"),
                {"state": state3, "code": "code-3"},
                follow=True,
            )
        self.assertRedirects(resp3, reverse("accounts:login"))
        self.assertContains(resp3, "Tài khoản của bạn đang bị khóa.")

        # 4. Invalid CSRF state rejected
        resp_bad_state = self.client.get(
            reverse("accounts:google_callback"),
            {"state": "tampered-state", "code": "code-x"},
            follow=True,
        )
        self.assertRedirects(resp_bad_state, reverse("accounts:login"))
        self.assertContains(resp_bad_state, "Phiên xác thực Google không hợp lệ")


class ProfileAndAdminManagementTests(TestCase):
    def setUp(self):
        self.dept = Department.objects.create(code="HR", name="Phòng Nhân sự")
        self.pos = Position.objects.create(code="MGR", name="Trưởng phòng")
        self.admin = User.objects.create_user(
            email="admin@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.ADMIN,
        )
        self.student = User.objects.create_user(
            email="nv@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.STUDENT,
        )
        self.instructor = User.objects.create_user(
            email="gv@learnhub.vn",
            password="StrongPass123!",
            role=User.Role.INSTRUCTOR,
        )

    def test_student_profile_updates_company_info_and_blocks_email_role_tampering(self):
        self.client.force_login(self.student)
        with tempfile.TemporaryDirectory() as tmp_media:
            with override_settings(MEDIA_ROOT=tmp_media):
                avatar = SimpleUploadedFile("avatar.png", VALID_PNG_BYTES, content_type="image/png")
                resp = self.client.post(
                    reverse("accounts:profile"),
                    {
                        "first_name": "Hùng",
                        "last_name": "Lê",
                        "phone": "0912345678",
                        "avatar": avatar,
                        "email": "hacked@learnhub.vn",
                        "role": User.Role.ADMIN,
                        "employee_code": "NV-999",
                        "department": self.dept.pk,
                        "position": self.pos.pk,
                        "work_unit": "Khối Vận hành",
                    },
                )
        self.assertRedirects(resp, reverse("accounts:profile"))
        self.student.refresh_from_db()
        self.assertEqual(self.student.email, "nv@learnhub.vn")
        self.assertEqual(self.student.role, User.Role.STUDENT)
        self.assertEqual(self.student.first_name, "Hùng")
        self.assertEqual(self.student.student_profile.employee_code, "NV-999")
        self.assertEqual(self.student.student_profile.department, self.dept)
        self.assertEqual(self.student.student_profile.position, self.pos)

    def test_profile_rejects_invalid_or_oversized_avatar(self):
        self.client.force_login(self.student)
        fake_png = SimpleUploadedFile("fake.png", b"NOT_A_REAL_PNG_FILE", content_type="image/png")
        resp_fake = self.client.post(
            reverse("accounts:profile"),
            {"first_name": "Hùng", "last_name": "Lê", "phone": "", "avatar": fake_png},
        )
        self.assertEqual(resp_fake.status_code, 200)
        self.assertContains(resp_fake, "không phải định dạng JPG hoặc PNG hợp lệ")

        big_png = SimpleUploadedFile(
            "big.png",
            VALID_PNG_BYTES + b"\x00" * (2 * 1024 * 1024 + 10),
            content_type="image/png",
        )
        resp_big = self.client.post(
            reverse("accounts:profile"),
            {"first_name": "Hùng", "last_name": "Lê", "phone": "", "avatar": big_png},
        )
        self.assertEqual(resp_big.status_code, 200)
        self.assertContains(resp_big, "không được vượt quá 2 MB")

    def test_instructor_profile_updates_guest_lecturer_credentials(self):
        self.client.force_login(self.instructor)
        resp = self.client.post(
            reverse("accounts:profile"),
            {
                "first_name": "Tuấn",
                "last_name": "Phạm",
                "phone": "0988777666",
                "instructor_code": "GV-007",
                "degree": "Tiến sĩ Khoa học Máy tính",
                "qualification": "Giảng viên chính",
                "certificates": "AWS Solutions Architect, Nghiệp vụ Sư phạm",
                "specialty": "Django & Hệ thống phân tán",
                "years_of_experience": 12,
                "organization": "Đại học Bách Khoa",
                "bio": "Chuyên gia tư vấn kiến trúc phần mềm doanh nghiệp.",
                "portfolio_url": "https://example.com/tuan-pham",
            },
        )
        self.assertRedirects(resp, reverse("accounts:profile"))
        profile = InstructorProfile.objects.get(user=self.instructor)
        self.assertEqual(profile.instructor_code, "GV-007")
        self.assertEqual(profile.degree, "Tiến sĩ Khoa học Máy tính")
        self.assertEqual(profile.years_of_experience, 12)
        self.assertIn("AWS", profile.certificates)

    def test_admin_user_management_blocks_self_lock_and_self_demotion(self):
        self.client.force_login(self.admin)

        # Cannot self-lock
        resp_self_lock = self.client.post(
            reverse("accounts:admin_user_update", args=[self.admin.pk]),
            {"action": "lock"},
            follow=True,
        )
        self.admin.refresh_from_db()
        self.assertTrue(self.admin.is_active)
        self.assertContains(resp_self_lock, "không thể tự khóa")

        # Cannot self-demote
        resp_self_demote = self.client.post(
            reverse("accounts:admin_user_update", args=[self.admin.pk]),
            {"action": "save_role", "role": User.Role.STUDENT},
            follow=True,
        )
        self.admin.refresh_from_db()
        self.assertEqual(self.admin.role, User.Role.ADMIN)
        self.assertContains(resp_self_demote, "không thể tự hạ quyền")

        # Can lock & change role of another user (auto-creates InstructorProfile)
        self.client.post(
            reverse("accounts:admin_user_update", args=[self.student.pk]),
            {"action": "lock", "role": User.Role.INSTRUCTOR},
        )
        self.student.refresh_from_db()
        self.assertFalse(self.student.is_active)
        self.assertEqual(self.student.role, User.Role.INSTRUCTOR)
        self.assertTrue(InstructorProfile.objects.filter(user=self.student).exists())
