from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AccountRegistrationTests(TestCase):
    def test_register_page_renders_styled_template(self):
        response = self.client.get(reverse("accounts:register"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "accounts/auth.css")

    def test_register_creates_staff_user_with_hashed_password(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "email": "NewUser@LearnHub.VN",
                "first_name": "Phát",
                "last_name": "Đỗ",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertRedirects(response, reverse("accounts:register_complete"))
        user = User.objects.get(email="newuser@learnhub.vn")
        self.assertEqual(user.role, User.Role.STAFF)
        self.assertTrue(user.check_password("StrongPass123!"))

    def test_register_rejects_duplicate_email(self):
        User.objects.create_user(email="dup@learnhub.vn", password="StrongPass123!")
        response = self.client.post(
            reverse("accounts:register"),
            {
                "email": "DUP@learnhub.vn",
                "first_name": "Test",
                "last_name": "User",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(User.objects.filter(email="dup@learnhub.vn").count(), 1)
