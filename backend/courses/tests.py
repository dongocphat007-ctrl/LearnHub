from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.test import TestCase

from courses.models import (
    Category,
    Choice,
    Course,
    Lesson,
    Question,
    Quiz,
    Section,
    Topic,
)

User = get_user_model()


class CourseModelsTests(TestCase):
    def setUp(self):
        self.instructor = User.objects.create_user(
            email="instructor@learnhub.local",
            password="StrongPassword123!",
        )
        self.category = Category.objects.create(name="Lập trình Web")
        self.course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Django Nâng Cao",
            price=Decimal("499000"),
        )
        self.section = Section.objects.create(
            course=self.course,
            title="Chương 1: Khởi động",
            order=1,
        )
        self.lesson = Lesson.objects.create(
            section=self.section,
            title="Giới thiệu khóa học",
            order=1,
            is_preview=True,
        )
        self.topic = Topic.objects.create(course=self.course, name="ORM")
        self.quiz = Quiz.objects.create(
            course=self.course,
            lesson=self.lesson,
            title="Quiz chương 1",
        )

    def test_course_defaults_and_slug(self):
        self.assertEqual(self.course.status, Course.Status.DRAFT)
        self.assertEqual(self.course.slug, "django-nang-cao")
        self.assertEqual(self.category.slug, "lap-trinh-web")
        self.assertTrue(self.lesson.is_preview)

    def test_course_rejects_negative_price(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Course.objects.create(
                    category=self.category,
                    instructor=self.instructor,
                    title="Khóa giá âm",
                    price=Decimal("-1000"),
                )

    def test_topic_unique_per_course(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Topic.objects.create(course=self.course, name="ORM")

    def test_quiz_enforces_pass_score_range(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Quiz.objects.create(
                    course=self.course,
                    title="Quiz điểm vượt ngưỡng",
                    pass_score=101,
                )

    def test_question_topic_nullable_and_choice_happy_path(self):
        question = Question.objects.create(
            quiz=self.quiz,
            topic=None,
            content="Django dùng ORM gì?",
        )
        choice = Choice.objects.create(
            question=question,
            content="Django ORM tích hợp sẵn",
            is_correct=True,
        )
        self.assertIsNone(question.topic)
        self.assertTrue(choice.is_correct)

    def test_question_rejects_topic_from_other_course(self):
        other_course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Python Cơ Bản",
            price=Decimal("299000"),
        )
        other_topic = Topic.objects.create(course=other_course, name="Vòng lặp")
        question = Question(
            quiz=self.quiz,
            topic=other_topic,
            content="Câu hỏi lệch khóa",
        )
        with self.assertRaises(ValidationError):
            question.full_clean()

    def test_quiz_rejects_lesson_from_other_course(self):
        other_course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="SQL Thực Chiến",
            price=Decimal("399000"),
        )
        other_section = Section.objects.create(
            course=other_course,
            title="Chương 1",
            order=1,
        )
        other_lesson = Lesson.objects.create(
            section=other_section,
            title="SELECT cơ bản",
            order=1,
        )
        quiz = Quiz(
            course=self.course,
            lesson=other_lesson,
            title="Quiz lệch bài học",
        )
        with self.assertRaises(ValidationError):
            quiz.full_clean()

    def test_question_enforces_positive_points(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Question.objects.create(
                    quiz=self.quiz,
                    content="Câu hỏi 0 điểm",
                    points=0,
                )

    def test_course_and_category_deduplicate_colliding_slugs(self):
        duplicate_course_1 = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Django Nâng Cao",
            price=Decimal("399000"),
        )
        duplicate_course_2 = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="Django Nang Cao",
            price=Decimal("299000"),
        )
        colliding_category = Category.objects.create(name="Lap trinh Web")
        self.assertEqual(duplicate_course_1.slug, "django-nang-cao-2")
        self.assertEqual(duplicate_course_2.slug, "django-nang-cao-3")
        self.assertEqual(colliding_category.slug, "lap-trinh-web-2")

    def test_topic_slug_deduplicates_within_course_and_enforces_unique_constraint(self):
        topic_vi = Topic.objects.create(course=self.course, name="Cơ bản")
        topic_ascii = Topic.objects.create(course=self.course, name="Co ban")
        other_course = Course.objects.create(
            category=self.category,
            instructor=self.instructor,
            title="FastAPI Thực Chiến",
            price=Decimal("350000"),
        )
        other_course_topic = Topic.objects.create(course=other_course, name="Cơ bản")

        self.assertEqual(topic_vi.slug, "co-ban")
        self.assertEqual(topic_ascii.slug, "co-ban-2")
        self.assertEqual(other_course_topic.slug, "co-ban")

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Topic.objects.create(
                    course=self.course,
                    name="Chủ đề khác nhưng trùng slug cứng",
                    slug="co-ban",
                )
