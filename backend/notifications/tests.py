from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from notifications.models import Notification
from notifications.services import create_notification, get_unread_count

User = get_user_model()


class NotificationServiceAndViewsTests(TestCase):
    def setUp(self):
        self.password = "Password@123"
        self.user_a = User.objects.create_user(
            email="noti.a@learnhub.vn",
            password=self.password,
            role=User.Role.STUDENT,
        )
        self.user_b = User.objects.create_user(
            email="noti.b@learnhub.vn",
            password=self.password,
            role=User.Role.STUDENT,
        )

    def test_create_notification_contract_and_idempotent_event_key(self):
        first = create_notification(
            self.user_a,
            "Thanh toán đơn hàng LH001 thành công",
            "/accounts/profile/",
            category=Notification.Category.PAYMENT,
            event_key="order-paid:LH001",
        )
        duplicate = create_notification(
            self.user_a,
            "Thanh toán đơn hàng LH001 thành công (replay)",
            "/accounts/profile/",
            category=Notification.Category.PAYMENT,
            event_key="order-paid:LH001",
        )
        other_user = create_notification(
            self.user_b,
            "Thông báo cùng event_key cho user khác",
            "/accounts/profile/",
            event_key="order-paid:LH001",
        )

        self.assertEqual(first.pk, duplicate.pk)
        self.assertNotEqual(first.pk, other_user.pk)
        self.assertFalse(first.is_read)
        self.assertEqual(get_unread_count(self.user_a), 1)
        self.assertEqual(get_unread_count(self.user_b), 1)

    def test_create_notification_sanitizes_unsafe_links_and_validates_inputs(self):
        xss_noti = create_notification(self.user_a, "Link XSS bị lọc", "javascript:alert(1)")
        proto_rel = create_notification(self.user_a, "Link protocol-relative bị lọc", "//evil.example/phish")
        self.assertEqual(xss_noti.link, "")
        self.assertEqual(proto_rel.link, "")

        with self.assertRaises(ValueError):
            create_notification(self.user_a, "   ")
        with self.assertRaises(ValueError):
            create_notification(None, "Thiếu người nhận")

    def test_notification_list_requires_login_and_scopes_to_owner(self):
        create_notification(self.user_a, "Thông báo riêng của A", "/accounts/profile/")
        create_notification(self.user_b, "Thông báo bí mật của B", "/accounts/profile/")

        anon_res = self.client.get(reverse("notifications:list"))
        self.assertEqual(anon_res.status_code, 302)
        self.assertIn(reverse("accounts:login"), anon_res["Location"])

        self.client.force_login(self.user_a)
        res = self.client.get(reverse("notifications:list"))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Thông báo riêng của A")
        self.assertNotContains(res, "Thông báo bí mật của B")
        self.assertEqual(res.context["unread_notifications_count"], 1)

    def test_mark_read_enforces_ownership_and_blocks_open_redirect(self):
        noti_a = create_notification(self.user_a, "Mở hồ sơ của A", "/accounts/profile/")
        noti_external = create_notification(self.user_a, "Link ngoài không tin cậy", "https://evil.example/steal")
        noti_b = create_notification(self.user_b, "Thông báo của B", "/accounts/profile/")

        self.client.force_login(self.user_a)

        # User A không được đánh dấu thông báo của User B -> 404
        res_forbidden = self.client.post(reverse("notifications:mark_read", args=[noti_b.pk]))
        self.assertEqual(res_forbidden.status_code, 404)
        noti_b.refresh_from_db()
        self.assertFalse(noti_b.is_read)

        # User A đánh dấu thông báo của mình -> đã đọc và chuyển tới link nội bộ hợp lệ
        res_ok = self.client.post(reverse("notifications:mark_read", args=[noti_a.pk]))
        self.assertRedirects(res_ok, "/accounts/profile/")
        noti_a.refresh_from_db()
        self.assertTrue(noti_a.is_read)
        self.assertIsNotNone(noti_a.read_at)

        # Link ngoài bị chặn open redirect -> quay về danh sách thông báo
        res_ext = self.client.post(reverse("notifications:mark_read", args=[noti_external.pk]))
        self.assertRedirects(res_ext, reverse("notifications:list"))
        noti_external.refresh_from_db()
        self.assertTrue(noti_external.is_read)

    def test_mark_all_as_read_updates_only_current_user(self):
        create_notification(self.user_a, "A1")
        create_notification(self.user_a, "A2")
        create_notification(self.user_b, "B1")

        self.client.force_login(self.user_a)
        res = self.client.post(reverse("notifications:mark_all_read"))
        self.assertRedirects(res, reverse("notifications:list"))

        self.assertEqual(get_unread_count(self.user_a), 0)
        self.assertEqual(get_unread_count(self.user_b), 1)

        res_unread = self.client.get(reverse("notifications:list") + "?filter=unread")
        self.assertContains(res_unread, "Chưa có thông báo nào")
