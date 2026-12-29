# ERD khởi đầu cho Course, Lesson, Topic và Quiz (LearnHub)

> **Người phụ trách:** Nguyễn Thị Yến Nhi (`courses`)
> **Phạm vi Tuần 1:** Nền dữ liệu cho `EPIC-COURSE`, `REQ-RADAR-01` (`Topic`, `Question.topic`), và nền tảng cho `REQ-AI-06`/`REQ-AI-07`/`REQ-INSTR`.

```mermaid
erDiagram
    USER ||--o{ COURSE : "instructor creates"
    CATEGORY ||--o{ COURSE : "categorizes"
    COURSE ||--o{ SECTION : "has"
    SECTION ||--o{ LESSON : "contains"
    COURSE ||--o{ TOPIC : "defines"
    COURSE ||--o{ QUIZ : "has"
    LESSON ||--o| QUIZ : "optional quiz"
    QUIZ ||--o{ QUESTION : "contains"
    TOPIC |o--o{ QUESTION : "tags (nullable)"
    QUESTION ||--o{ CHOICE : "has"

    CATEGORY {
        bigint id PK
        varchar name UK
        varchar slug UK
        text description
    }

    COURSE {
        bigint id PK
        bigint category_id FK
        bigint instructor_id FK "accounts.User"
        varchar title
        varchar slug UK
        varchar short_description
        text description
        varchar thumbnail_url
        numeric price "VND, decimal(12,0), >= 0"
        varchar level "beginner|intermediate|advanced"
        varchar status "draft|pending_review|published|rejected|archived"
        text rejection_reason
        datetime created_at
        datetime updated_at
    }

    SECTION {
        bigint id PK
        bigint course_id FK
        varchar title
        int order
    }

    LESSON {
        bigint id PK
        bigint section_id FK
        varchar title
        varchar lesson_type "video|article|document|quiz"
        varchar video_url
        varchar document_url
        text content
        int duration_minutes
        int order
        boolean is_preview
        datetime created_at
    }

    TOPIC {
        bigint id PK
        bigint course_id FK
        varchar name
        varchar slug
    }

    QUIZ {
        bigint id PK
        bigint course_id FK
        bigint lesson_id FK "nullable"
        varchar title
        text description
        smallint pass_score "0-100, default 70"
        int time_limit_minutes "nullable"
        boolean is_published
        boolean is_ai_generated
    }

    QUESTION {
        bigint id PK
        bigint quiz_id FK
        bigint topic_id FK "nullable (REQ-RADAR-01)"
        text content
        varchar question_type "single|multiple"
        smallint points "default 1"
        int order
    }

    CHOICE {
        bigint id PK
        bigint question_id FK
        varchar content
        boolean is_correct
    }
```

## Ràng buộc & quy ước
- `COURSE.price`: thống nhất đơn vị **VND nguyên** (`DecimalField(max_digits=12, decimal_places=0)`) kèm check `price >= 0`.
- `COURSE.status`: mặc định `draft` (`REQ-COURSE-01`); `pending_review` / `published` / `rejected` (`rejection_reason`) / `archived` phục vụ `REQ-COURSE-03` & `REQ-COURSE-04`.
- `CATEGORY.slug`, `COURSE.slug`: tự sinh từ tên/tiêu đề tiếng Việt và tự thêm hậu tố `-2`, `-3`, ... nếu trùng để tránh `IntegrityError`.
- `TOPIC`: unique theo `(course, name)` (`uniq_topic_course_name`) và `(course, slug)` (`uniq_topic_course_slug`), tự chống trùng `slug` trong phạm vi từng khóa học; `QUESTION.topic` cho phép `NULL` (`REQ-RADAR-01`) và kiểm tra cùng `course` trong `clean()`.
- `QUIZ.pass_score`: check `0..100`; `QUIZ.lesson` cho phép `NULL` và kiểm tra cùng `course` trong `clean()`.
- `QUESTION.points`: check `>= 1`.
- `COURSE.instructor`: FK tới `settings.AUTH_USER_MODEL` (`accounts.User`, đăng nhập bằng `email`, `username = None`).

## Contract & đầu nối sang module khác
- `orders.CartItem` và `orders.OrderItem` (Phát — tiếp quản từ Hiếu theo `DEC-010`): Tuần 2 chuyển `course_id` sang `ForeignKey("courses.Course", on_delete=models.PROTECT)`.
- `learning.Enrollment` và `learning.Progress` (Trang): FK sang `courses.Course` và `courses.Lesson`.
- `QuizAttempt` và `AttemptAnswer` (`REQ-RADAR-02`, Trang): thuộc app của Trang, **không tạo trong `courses`**; FK sang `courses.Quiz`, `courses.Question`, `courses.Choice`.
