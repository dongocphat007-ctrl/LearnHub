from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils.text import slugify


def _build_slug(text):
    return slugify(text.replace("đ", "d").replace("Đ", "D"))


def _generate_unique_slug(
    queryset,
    source_text,
    *,
    fallback,
    max_length,
    exclude_pk=None,
):
    base_slug = (_build_slug(source_text) or fallback)[:max_length].strip("-") or fallback
    if exclude_pk is not None:
        queryset = queryset.exclude(pk=exclude_pk)
    candidate = base_slug
    index = 2
    while queryset.filter(slug=candidate).exists():
        suffix = f"-{index}"
        trimmed_base = base_slug[: max_length - len(suffix)].rstrip("-")
        candidate = f"{trimmed_base}{suffix}"
        index += 1
    return candidate


class Category(models.Model):
    name = models.CharField("tên danh mục", max_length=150, unique=True)
    slug = models.SlugField("slug", max_length=170, unique=True, blank=True)
    description = models.TextField("mô tả", blank=True)

    class Meta:
        verbose_name = "danh mục"
        verbose_name_plural = "danh mục"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _generate_unique_slug(
                Category.objects.all(),
                self.name,
                fallback="category",
                max_length=170,
                exclude_pk=self.pk,
            )
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Course(models.Model):
    class Level(models.TextChoices):
        BEGINNER = "beginner", "Cơ bản"
        INTERMEDIATE = "intermediate", "Trung cấp"
        ADVANCED = "advanced", "Nâng cao"

    class Status(models.TextChoices):
        DRAFT = "draft", "Nháp"
        PENDING_REVIEW = "pending_review", "Chờ duyệt"
        PUBLISHED = "published", "Đã xuất bản"
        REJECTED = "rejected", "Bị từ chối"
        ARCHIVED = "archived", "Lưu trữ"

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="courses",
        verbose_name="danh mục",
    )
    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="taught_courses",
        verbose_name="giảng viên",
    )
    title = models.CharField("tên khóa học", max_length=255)
    slug = models.SlugField("slug", max_length=255, unique=True, blank=True)
    short_description = models.CharField("mô tả ngắn", max_length=500, blank=True)
    description = models.TextField("mô tả chi tiết", blank=True)
    thumbnail_url = models.URLField("ảnh bìa (URL)", blank=True)
    price = models.DecimalField(
        "giá (VND)",
        max_digits=12,
        decimal_places=0,
        default=Decimal("0"),
    )
    level = models.CharField(
        "cấp độ",
        max_length=20,
        choices=Level.choices,
        default=Level.BEGINNER,
    )
    status = models.CharField(
        "trạng thái",
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT,
        db_index=True,
    )
    rejection_reason = models.TextField("lý do từ chối", blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "khóa học"
        verbose_name_plural = "khóa học"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(price__gte=0),
                name="chk_course_price_non_negative",
            ),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = _generate_unique_slug(
                Course.objects.all(),
                self.title,
                fallback="course",
                max_length=255,
                exclude_pk=self.pk,
            )
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Section(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="sections",
        verbose_name="khóa học",
    )
    title = models.CharField("tên chương", max_length=255)
    order = models.PositiveIntegerField("thứ tự", default=1)

    class Meta:
        verbose_name = "chương"
        verbose_name_plural = "chương"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Lesson(models.Model):
    class LessonType(models.TextChoices):
        VIDEO = "video", "Video"
        ARTICLE = "article", "Bài đọc"
        DOCUMENT = "document", "Tài liệu"
        QUIZ = "quiz", "Quiz"

    section = models.ForeignKey(
        Section,
        on_delete=models.CASCADE,
        related_name="lessons",
        verbose_name="chương",
    )
    title = models.CharField("tên bài học", max_length=255)
    lesson_type = models.CharField(
        "loại bài học",
        max_length=20,
        choices=LessonType.choices,
        default=LessonType.VIDEO,
    )
    video_url = models.URLField("link video", blank=True)
    document_url = models.URLField("link tài liệu", blank=True)
    content = models.TextField("nội dung", blank=True)
    duration_minutes = models.PositiveIntegerField("thời lượng (phút)", default=0)
    order = models.PositiveIntegerField("thứ tự", default=1)
    is_preview = models.BooleanField("cho xem thử", default=False)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "bài học"
        verbose_name_plural = "bài học"
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.section.title} - {self.title}"


class Topic(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="topics",
        verbose_name="khóa học",
    )
    name = models.CharField("tên chủ đề", max_length=150)
    slug = models.SlugField("slug", max_length=170, blank=True)

    class Meta:
        verbose_name = "chủ đề (topic)"
        verbose_name_plural = "chủ đề (topic)"
        ordering = ["name"]
        constraints = [
            models.UniqueConstraint(
                fields=["course", "name"],
                name="uniq_topic_course_name",
            ),
            models.UniqueConstraint(
                fields=["course", "slug"],
                name="uniq_topic_course_slug",
            ),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            topic_qs = (
                Topic.objects.filter(course_id=self.course_id)
                if self.course_id
                else Topic.objects.none()
            )
            self.slug = _generate_unique_slug(
                topic_qs,
                self.name,
                fallback="topic",
                max_length=170,
                exclude_pk=self.pk,
            )
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.course.title} - {self.name}"


class Quiz(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="quizzes",
        verbose_name="khóa học",
    )
    lesson = models.OneToOneField(
        Lesson,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="quiz",
        verbose_name="bài học gắn kèm",
    )
    title = models.CharField("tiêu đề quiz", max_length=255)
    description = models.TextField("mô tả", blank=True)
    pass_score = models.PositiveSmallIntegerField(
        "điểm đạt (%)",
        default=70,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
    )
    time_limit_minutes = models.PositiveIntegerField(
        "giới hạn thời gian (phút)",
        null=True,
        blank=True,
    )
    is_published = models.BooleanField("đã xuất bản", default=False)
    is_ai_generated = models.BooleanField("tạo bằng AI", default=False)

    class Meta:
        verbose_name = "quiz"
        verbose_name_plural = "quiz"
        constraints = [
            models.CheckConstraint(
                condition=Q(pass_score__gte=0, pass_score__lte=100),
                name="chk_quiz_pass_score_range",
            ),
        ]

    def clean(self):
        super().clean()
        if (
            self.lesson_id
            and self.course_id
            and self.lesson.section.course_id != self.course_id
        ):
            raise ValidationError(
                {"lesson": "Bài học gắn kèm phải thuộc cùng khóa học với quiz."}
            )

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Question(models.Model):
    class QuestionType(models.TextChoices):
        SINGLE = "single", "Một đáp án"
        MULTIPLE = "multiple", "Nhiều đáp án"

    quiz = models.ForeignKey(
        Quiz,
        on_delete=models.CASCADE,
        related_name="questions",
        verbose_name="quiz",
    )
    topic = models.ForeignKey(
        Topic,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="questions",
        verbose_name="chủ đề (topic)",
    )
    content = models.TextField("nội dung câu hỏi")
    question_type = models.CharField(
        "loại câu hỏi",
        max_length=20,
        choices=QuestionType.choices,
        default=QuestionType.SINGLE,
    )
    points = models.PositiveSmallIntegerField(
        "điểm",
        default=1,
        validators=[MinValueValidator(1)],
    )
    order = models.PositiveIntegerField("thứ tự", default=1)

    class Meta:
        verbose_name = "câu hỏi"
        verbose_name_plural = "câu hỏi"
        ordering = ["order", "id"]
        constraints = [
            models.CheckConstraint(
                condition=Q(points__gte=1),
                name="chk_question_points_positive",
            ),
        ]

    def clean(self):
        super().clean()
        if (
            self.topic_id
            and self.quiz_id
            and self.topic.course_id != self.quiz.course_id
        ):
            raise ValidationError(
                {"topic": "Chủ đề phải thuộc cùng khóa học với quiz."}
            )

    def __str__(self):
        return self.content[:60]


class Choice(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices",
        verbose_name="câu hỏi",
    )
    content = models.CharField("nội dung đáp án", max_length=255)
    is_correct = models.BooleanField("đáp án đúng", default=False)

    class Meta:
        verbose_name = "đáp án"
        verbose_name_plural = "đáp án"

    def __str__(self):
        return self.content
