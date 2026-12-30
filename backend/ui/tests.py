from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from ui import views as ui_views

User = get_user_model()


class UiDiscoveryPagesTests(TestCase):
    def test_home_renders_auth_link_for_anonymous_user(self):
        response = self.client.get(reverse("ui:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, reverse("accounts:login"))
        self.assertNotContains(response, reverse("accounts:register"))
        self.assertContains(response, "Tiếp tục học")

    def test_home_renders_authenticated_user_identity_in_header(self):
        user = User.objects.create_user(
            email="learner@learnhub.local",
            password="StrongPassword123!",
        )
        self.client.force_login(user)
        response = self.client.get(reverse("ui:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "learner@learnhub.local")
        self.assertContains(response, reverse("accounts:logout"))
        self.assertNotContains(response, reverse("accounts:register"))

    def test_home_handles_courses_without_progress_gracefully(self):
        no_progress_courses = [{**course, "progress": 0} for course in ui_views.COURSES]
        with patch.object(ui_views, "COURSES", no_progress_courses):
            response = self.client.get(reverse("ui:home"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["learning_course"]["id"], no_progress_courses[0]["id"])

    def test_home_handles_empty_courses_without_crashing(self):
        with patch.object(ui_views, "COURSES", []):
            response = self.client.get(reverse("ui:home"))
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.context["learning_course"])
        self.assertContains(response, "Hiện chưa có khóa học nổi bật nào.")

    def test_course_list_search_filter_and_pagination(self):
        response = self.client.get(reverse("ui:course_list"), {"q": "Python", "price": "500-700"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["result_count"], 1)

        empty_response = self.client.get(reverse("ui:course_list"), {"q": "khong-ton-tai-xyz"})
        self.assertEqual(empty_response.status_code, 200)
        self.assertEqual(empty_response.context["result_count"], 0)

        live_response = self.client.get(reverse("ui:course_list"), {"delivery": "live_meet"})
        self.assertEqual(live_response.status_code, 200)
        self.assertContains(live_response, "Học trực tiếp")
        self.assertEqual(live_response.context["result_count"], 3)

        recorded_response = self.client.get(reverse("ui:course_list"), {"delivery": "recorded_youtube"})
        self.assertEqual(recorded_response.status_code, 200)
        self.assertContains(recorded_response, "Video có sẵn")
        self.assertEqual(recorded_response.context["result_count"], 3)

    def test_youtube_embed_url_helper_normalizes_supported_links(self):
        self.assertEqual(
            ui_views.build_youtube_embed_url("https://youtu.be/cZQ6m3W4OU4?si=azwfLMjik3QhN4qG"),
            "https://www.youtube.com/embed/cZQ6m3W4OU4",
        )
        self.assertEqual(
            ui_views.build_youtube_embed_url("https://www.youtube.com/watch?v=cZQ6m3W4OU4&t=30s"),
            "https://www.youtube.com/embed/cZQ6m3W4OU4",
        )
        self.assertEqual(ui_views.build_youtube_embed_url("https://example.com/watch?v=cZQ6m3W4OU4"), "")
        self.assertEqual(ui_views.build_youtube_embed_url("javascript:alert(1)"), "")

    def test_course_detail_happy_path_and_404(self):
        recorded_response = self.client.get(reverse("ui:course_detail", args=[1]))
        self.assertEqual(recorded_response.status_code, 200)
        self.assertContains(recorded_response, "Video có sẵn")
        self.assertContains(recorded_response, "https://www.youtube.com/embed/cZQ6m3W4OU4?end=103&amp;enablejsapi=1&amp;controls=0")
        self.assertContains(recorded_response, 'referrerpolicy="strict-origin-when-cross-origin"')
        self.assertContains(recorded_response, 'id="lh-lesson-scrubber"')
        self.assertContains(recorded_response, 'id="lh-play-pause-btn"')
        self.assertContains(recorded_response, 'id="lh-fullscreen-btn"')
        self.assertContains(recorded_response, 'id="lh-autonext-checkbox"')
        self.assertContains(recorded_response, 'id="lh-segment-end-overlay"')
        self.assertContains(recorded_response, 'id="lh-real-watch-badge"')
        self.assertContains(recorded_response, "Đang phát")
        self.assertContains(recorded_response, "Chưa mở")
        self.assertContains(recorded_response, "learnhub.css?v=20261229d")
        self.assertEqual(recorded_response.context["total_split_lessons"], 31)
        self.assertEqual(recorded_response.context["active_lesson"]["index"], 1)

        lesson4_response = self.client.get(reverse("ui:course_detail", args=[1]), {"lesson": "4"})
        self.assertEqual(lesson4_response.status_code, 200)
        self.assertEqual(lesson4_response.context["active_lesson"]["index"], 4)
        self.assertContains(lesson4_response, "Biến và Kiểu dữ liệu")
        self.assertContains(lesson4_response, "https://www.youtube.com/embed/cZQ6m3W4OU4?start=419&amp;end=910&amp;enablejsapi=1&amp;controls=0")

        lesson31_response = self.client.get(reverse("ui:course_detail", args=[1]), {"lesson": "31"})
        self.assertEqual(lesson31_response.status_code, 200)
        self.assertEqual(lesson31_response.context["active_lesson"]["index"], 31)
        self.assertContains(lesson31_response, "Ứng dụng thi trắc nghiệm")
        self.assertContains(lesson31_response, "https://www.youtube.com/embed/cZQ6m3W4OU4?start=11236&amp;enablejsapi=1&amp;controls=0")

        invalid_lesson_response = self.client.get(reverse("ui:course_detail", args=[1]), {"lesson": "999"})
        self.assertEqual(invalid_lesson_response.status_code, 200)
        self.assertEqual(invalid_lesson_response.context["active_lesson"]["index"], 1)

        live_anon = self.client.get(reverse("ui:course_detail", args=[2]))
        self.assertEqual(live_anon.status_code, 200)
        self.assertContains(live_anon, "Học trực tiếp")
        self.assertNotContains(live_anon, "meet.google.com/learnhub-uiux-live")

        user = User.objects.create_user(email="meet.student@learnhub.local", password="StrongPassword123!")
        self.client.force_login(user)
        live_auth = self.client.get(reverse("ui:course_detail", args=[2]))
        self.assertContains(live_auth, "meet.google.com/learnhub-uiux-live")

        missing_response = self.client.get(reverse("ui:course_detail", args=[99999]))
        self.assertEqual(missing_response.status_code, 404)
