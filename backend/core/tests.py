import io
import json
import urllib.error
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.core.management import call_command
from django.test import TestCase, override_settings

from accounts.models import Department, InstructorProfile, Position, StudentProfile
from core.ai_service import (
    DEFAULT_FALLBACK_MESSAGE,
    INACTIVE_USER_MESSAGE,
    INVALID_PROMPT_MESSAGE,
    QUOTA_EXCEEDED_MESSAGE,
    ask_ai,
    get_remaining_ai_quota,
)
from core.models import AICacheEntry, AIUsageRecord
from core.youtube import (
    PYTHON_BASIC_SECTION_GROUPS,
    PYTHON_BASIC_YOUTUBE_CHAPTERS,
    PYTHON_BASIC_YOUTUBE_URL,
    build_youtube_embed_url,
    parse_youtube_chapters,
    split_youtube_video_into_sections,
)
from courses.models import Category, Choice, Course, Lesson, Question, Quiz, Section, Topic
from notifications.models import Notification
from orders.models import Order, OrderItem, Voucher

User = get_user_model()


class _FakeHTTPResponse:
    def __init__(self, payload: dict):
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self):
        return self._raw

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        return False


class AskAIServiceTests(TestCase):
    def setUp(self):
        cache.clear()
        self.student = User.objects.create_user(
            email="ai.student@learnhub.vn",
            password="Password@123",
            role=User.Role.STUDENT,
        )
        self.other_student = User.objects.create_user(
            email="ai.other@learnhub.vn",
            password="Password@123",
            role=User.Role.STUDENT,
        )

    @override_settings(AI_PROVIDER="fallback", GEMINI_API_KEY="", OPENAI_API_KEY="")
    def test_ask_ai_fallback_when_unconfigured_does_not_crash(self):
        result = ask_ai("Gợi ý khóa học Django", user=self.student)
        self.assertEqual(result, DEFAULT_FALLBACK_MESSAGE)
        self.assertEqual(AICacheEntry.objects.count(), 0)
        self.assertEqual(AIUsageRecord.objects.count(), 0)

    @override_settings(
        AI_PROVIDER="gemini",
        GEMINI_API_KEY="fake-gemini-key",
        GEMINI_MODEL="gemini-2.0-flash",
        AI_DAILY_QUOTA=2,
    )
    @patch("core.ai_service.urllib.request.urlopen")
    def test_ask_ai_gemini_success_caches_and_preserves_quota(self, mock_urlopen):
        mock_urlopen.return_value = _FakeHTTPResponse(
            {
                "candidates": [
                    {
                        "content": {
                            "parts": [{"text": "Bạn nên bắt đầu với khóa Django Thực Chiến."}]
                        }
                    }
                ]
            }
        )

        first = ask_ai("Tôi nên học khóa nào trước?", system="Bạn là trợ lý LearnHub.", user=self.student)
        second = ask_ai("Tôi nên học khóa nào trước?", system="Bạn là trợ lý LearnHub.", user=self.student)

        self.assertEqual(first, "Bạn nên bắt đầu với khóa Django Thực Chiến.")
        self.assertEqual(second, first)
        self.assertEqual(mock_urlopen.call_count, 1)
        self.assertEqual(AICacheEntry.objects.count(), 1)
        self.assertEqual(get_remaining_ai_quota(self.student), 1)

        sent_request = mock_urlopen.call_args.args[0]
        self.assertEqual(sent_request.get_header("X-goog-api-key"), "fake-gemini-key")

    @override_settings(
        AI_PROVIDER="openai",
        OPENAI_API_KEY="fake-openai-key",
        OPENAI_MODEL="gpt-4o-mini",
        AI_DAILY_QUOTA=5,
    )
    @patch("core.ai_service.urllib.request.urlopen")
    def test_ask_ai_openai_success(self, mock_urlopen):
        mock_urlopen.return_value = _FakeHTTPResponse(
            {
                "choices": [
                    {"message": {"content": "Tóm tắt bài học: dùng select_related để tránh N+1."}}
                ]
            }
        )

        result = ask_ai("Tóm tắt bài ORM", system="Tóm tắt ngắn gọn", user=self.student)
        self.assertIn("select_related", result)
        self.assertEqual(mock_urlopen.call_count, 1)
        sent_request = mock_urlopen.call_args.args[0]
        self.assertEqual(sent_request.get_header("Authorization"), "Bearer fake-openai-key")

    @override_settings(
        AI_PROVIDER="gemini",
        GEMINI_API_KEY="fake-gemini-key",
        AI_DAILY_QUOTA=1,
    )
    @patch("core.ai_service.urllib.request.urlopen")
    def test_ask_ai_enforces_daily_quota_per_user(self, mock_urlopen):
        mock_urlopen.side_effect = [
            _FakeHTTPResponse({"candidates": [{"content": {"parts": [{"text": "Trả lời 1"}]}}]}),
            _FakeHTTPResponse({"candidates": [{"content": {"parts": [{"text": "Trả lời cho user 2"}]}}]}),
        ]

        first = ask_ai("Câu hỏi 1", user=self.student)
        blocked = ask_ai("Câu hỏi 2 khác hoàn toàn", user=self.student)
        other_user_reply = ask_ai("Câu hỏi của người khác", user=self.other_student)

        self.assertEqual(first, "Trả lời 1")
        self.assertEqual(blocked, QUOTA_EXCEEDED_MESSAGE)
        self.assertEqual(other_user_reply, "Trả lời cho user 2")
        self.assertEqual(mock_urlopen.call_count, 2)
        self.assertEqual(get_remaining_ai_quota(self.student), 0)
        self.assertEqual(get_remaining_ai_quota(self.other_student), 0)

    @override_settings(
        AI_PROVIDER="gemini",
        GEMINI_API_KEY="fake-gemini-key",
        AI_DAILY_QUOTA=3,
    )
    @patch("core.ai_service.urllib.request.urlopen")
    def test_ask_ai_timeout_and_url_error_return_fallback_without_spending_quota(self, mock_urlopen):
        mock_urlopen.side_effect = TimeoutError("Provider timed out")
        res_timeout = ask_ai("Hỏi khi timeout", user=self.student, fallback="Dự phòng tùy biến")
        self.assertEqual(res_timeout, "Dự phòng tùy biến")
        self.assertEqual(get_remaining_ai_quota(self.student), 3)
        self.assertEqual(AICacheEntry.objects.count(), 0)

        mock_urlopen.side_effect = urllib.error.URLError("Network unreachable")
        res_network = ask_ai("Hỏi khi mất mạng", user=self.student)
        self.assertEqual(res_network, DEFAULT_FALLBACK_MESSAGE)
        self.assertEqual(get_remaining_ai_quota(self.student), 3)

    @override_settings(AI_PROVIDER="gemini", GEMINI_API_KEY="fake-gemini-key")
    @patch("core.ai_service.urllib.request.urlopen")
    def test_ask_ai_blocks_inactive_user_and_empty_prompt(self, mock_urlopen):
        self.student.is_active = False
        self.student.save(update_fields=["is_active"])

        self.assertEqual(ask_ai("Câu hỏi hợp lệ", user=self.student), INACTIVE_USER_MESSAGE)
        self.assertEqual(ask_ai("   ", user=self.other_student), INVALID_PROMPT_MESSAGE)
        self.assertEqual(mock_urlopen.call_count, 0)


class SeedDemoCommandTests(TestCase):
    def test_seed_demo_is_idempotent_and_respects_dec007_profiles(self):
        out1 = io.StringIO()
        call_command("seed_demo", stdout=out1)
        self.assertIn("thành công", out1.getvalue())

        snapshot_first = {
            "users": User.objects.count(),
            "departments": Department.objects.count(),
            "positions": Position.objects.count(),
            "student_profiles": StudentProfile.objects.count(),
            "instructor_profiles": InstructorProfile.objects.count(),
            "categories": Category.objects.count(),
            "courses": Course.objects.count(),
            "sections": Section.objects.count(),
            "lessons": Lesson.objects.count(),
            "topics": Topic.objects.count(),
            "quizzes": Quiz.objects.count(),
            "questions": Question.objects.count(),
            "choices": Choice.objects.count(),
            "vouchers": Voucher.objects.count(),
            "orders": Order.objects.count(),
            "order_items": OrderItem.objects.count(),
            "notifications": Notification.objects.count(),
        }

        out2 = io.StringIO()
        call_command("seed_demo", stdout=out2)

        snapshot_second = {
            "users": User.objects.count(),
            "departments": Department.objects.count(),
            "positions": Position.objects.count(),
            "student_profiles": StudentProfile.objects.count(),
            "instructor_profiles": InstructorProfile.objects.count(),
            "categories": Category.objects.count(),
            "courses": Course.objects.count(),
            "sections": Section.objects.count(),
            "lessons": Lesson.objects.count(),
            "topics": Topic.objects.count(),
            "quizzes": Quiz.objects.count(),
            "questions": Question.objects.count(),
            "choices": Choice.objects.count(),
            "vouchers": Voucher.objects.count(),
            "orders": Order.objects.count(),
            "order_items": OrderItem.objects.count(),
            "notifications": Notification.objects.count(),
        }

        self.assertEqual(snapshot_first, snapshot_second)
        self.assertEqual(snapshot_first["users"], 5)
        self.assertEqual(snapshot_first["student_profiles"], 2)
        self.assertEqual(snapshot_first["instructor_profiles"], 2)
        self.assertEqual(snapshot_first["courses"], 3)
        self.assertEqual(snapshot_first["topics"], 4)
        self.assertEqual(snapshot_first["questions"], 4)
        self.assertEqual(snapshot_first["orders"], 1)

        python_course = Course.objects.get(slug="python-co-ban-video-youtube")
        self.assertEqual(python_course.sections.count(), 5)
        python_lessons = list(
            Lesson.objects.filter(section__course=python_course).order_by("section__order", "order")
        )
        self.assertEqual(len(python_lessons), 31)
        self.assertIn("end=103", python_lessons[0].video_url)
        self.assertIn("start=419&end=910", python_lessons[3].video_url)
        self.assertIn("start=11236", python_lessons[-1].video_url)
        self.assertNotIn("end=", python_lessons[-1].video_url)

        student_an = User.objects.get(email="hv.an@learnhub.local")
        self.assertEqual(student_an.role, User.Role.STUDENT)
        self.assertEqual(student_an.student_profile.department.code, "IT")
        self.assertEqual(student_an.student_profile.position.code, "STAFF")
        self.assertFalse(hasattr(student_an, "instructor_profile"))

        gv_python = User.objects.get(email="gv.python@learnhub.local")
        self.assertEqual(gv_python.role, User.Role.INSTRUCTOR)
        self.assertTrue(gv_python.instructor_profile.is_verified)
        self.assertIn("Tiến sĩ", gv_python.instructor_profile.degree)
        self.assertIn("AWS", gv_python.instructor_profile.certificates)
        self.assertFalse(hasattr(gv_python, "student_profile"))


class YouTubeChapterSplitterTests(TestCase):
    def test_parse_youtube_chapters_sorts_deduplicates_and_computes_ranges(self):
        raw = """
        [04:04] Bài 3 - Viết chương trình đầu tiên
        00:00 - Bài 1 - Giới thiệu
        01:43 - Bài 2 - Cài đặt
        01:43 - Trùng mốc sẽ bỏ qua
        Dòng không phải timestamp sẽ bỏ qua
        """
        parsed = parse_youtube_chapters(raw)
        self.assertEqual(len(parsed), 3)
        self.assertEqual(parsed[0]["start_seconds"], 0)
        self.assertEqual(parsed[0]["end_seconds"], 103)
        self.assertEqual(parsed[0]["time_range"], "00:00 – 01:43")
        self.assertEqual(parsed[1]["start_seconds"], 103)
        self.assertEqual(parsed[1]["end_seconds"], 244)
        self.assertIsNone(parsed[2]["end_seconds"])
        self.assertEqual(parsed[2]["end_label"], "Hết")

    def test_split_python_basic_video_creates_5_sections_and_31_lessons(self):
        sections = split_youtube_video_into_sections(
            PYTHON_BASIC_YOUTUBE_URL,
            PYTHON_BASIC_YOUTUBE_CHAPTERS,
            section_groups=PYTHON_BASIC_SECTION_GROUPS,
            preview_count=3,
        )
        self.assertEqual(len(sections), 5)
        flat = [lesson for sec in sections for lesson in sec["lessons"]]
        self.assertEqual(len(flat), 31)
        self.assertEqual(flat[0]["title"], "Giới thiệu về Python")
        self.assertEqual(flat[0]["embed_url"], "https://www.youtube.com/embed/cZQ6m3W4OU4?end=103&rel=0")
        self.assertEqual(flat[3]["title"], "Biến và Kiểu dữ liệu")
        self.assertEqual(
            flat[3]["embed_url"],
            "https://www.youtube.com/embed/cZQ6m3W4OU4?start=419&end=910&rel=0",
        )
        self.assertIn("enablejsapi=1", flat[3]["player_embed_url"])
        self.assertIn("controls=0", flat[3]["player_embed_url"])
        self.assertEqual(flat[3]["video_id"], "cZQ6m3W4OU4")
        self.assertEqual(flat[3]["watch_url"], "https://www.youtube.com/watch?v=cZQ6m3W4OU4&t=419s")
        self.assertEqual(flat[-1]["title"], "Ứng dụng thi trắc nghiệm")
        self.assertEqual(flat[-1]["embed_url"], "https://www.youtube.com/embed/cZQ6m3W4OU4?start=11236&rel=0")

    def test_split_rejects_untrusted_non_youtube_url(self):
        self.assertEqual(build_youtube_embed_url("https://evil.example/watch?v=cZQ6m3W4OU4"), "")
        self.assertEqual(
            split_youtube_video_into_sections("javascript:alert(1)", "00:00 - Demo"),
            [],
        )
