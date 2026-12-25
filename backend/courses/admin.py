from django.contrib import admin

from .models import Category, Choice, Course, Lesson, Question, Quiz, Section, Topic


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}


class SectionInline(admin.TabularInline):
    model = Section
    extra = 1


class TopicInline(admin.TabularInline):
    model = Topic
    extra = 1
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "instructor",
        "price",
        "level",
        "status",
        "created_at",
    )
    list_filter = ("status", "level", "category")
    search_fields = ("title", "short_description", "instructor__email")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [TopicInline, SectionInline]


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1


@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "order")
    list_filter = ("course",)
    search_fields = ("title", "course__title")
    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "section",
        "lesson_type",
        "duration_minutes",
        "order",
        "is_preview",
    )
    list_filter = ("lesson_type", "is_preview", "section__course")
    search_fields = ("title", "section__title")


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ("name", "course", "slug")
    list_filter = ("course",)
    search_fields = ("name", "course__title")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "course",
        "lesson",
        "pass_score",
        "time_limit_minutes",
        "is_published",
        "is_ai_generated",
    )
    list_filter = ("is_published", "is_ai_generated", "course")
    search_fields = ("title", "course__title")


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 4


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("content", "quiz", "topic", "question_type", "points", "order")
    list_filter = ("question_type", "quiz", "topic")
    search_fields = ("content", "quiz__title")
    inlines = [ChoiceInline]


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ("content", "question", "is_correct")
    list_filter = ("is_correct",)
    search_fields = ("content",)
