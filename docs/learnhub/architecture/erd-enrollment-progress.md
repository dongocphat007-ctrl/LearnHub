# ERD Enrollment và tiến độ học tập LearnHub

```mermaid
erDiagram
    USER ||--o{ ENROLLMENT : owns
    USER ||--o{ COURSE : teaches
    CATEGORY ||--o{ COURSE : classifies
    COURSE ||--o{ ENROLLMENT : grants_access
    COURSE ||--o{ SECTION : contains
    SECTION ||--o{ LESSON : contains
    ENROLLMENT ||--o{ LESSON_PROGRESS : tracks
    LESSON ||--o{ LESSON_PROGRESS : records

    ENROLLMENT {
        bigint id PK
        bigint user_id FK
        bigint course_id FK
    }

    SECTION {
        bigint id PK
        bigint course_id FK
        int order
    }

    LESSON {
        bigint id PK
        bigint section_id FK
        int order
        varchar content_type
        boolean is_preview
    }

    LESSON_PROGRESS {
        bigint id PK
        bigint enrollment_id FK
        bigint lesson_id FK
        boolean is_completed
    }

    USER {
        bigint id PK
    }

    COURSE {
        bigint id PK
        bigint instructor_id FK
        bigint category_id FK
        varchar name
        text description
        varchar cover_image
        decimal price
        varchar status
    }

    CATEGORY {
        bigint id PK
    }
```

Enrollment thuộc một User và một Course; unique constraint trên `(user_id, course_id)` bảo đảm mỗi học viên chỉ có một Enrollment cho mỗi khóa. Enrollment được tạo khi đơn thanh toán hoàn tất. Chỉ Enrollment của học viên hiện tại được dùng để cấp quyền học và hiển thị khóa đã sở hữu.

Course thuộc một danh mục và có giảng viên sở hữu; trạng thái mặc định là nháp, giá không âm. Course được tổ chức thành Section và Lesson có thứ tự. Lesson hỗ trợ video, tài liệu hoặc link YouTube/Drive; chỉ Lesson được đánh dấu `is_preview` mới xem được khi chưa có Enrollment.

LessonProgress ghi nhận việc hoàn thành Lesson trong phạm vi Enrollment; unique constraint trên `(enrollment_id, lesson_id)` tránh tạo nhiều bản ghi tiến độ cho cùng bài học của một lượt ghi danh. `get_progress_percent(user, course)` là nguồn tính phần trăm tiến độ. Backend phải xác minh Lesson thuộc Course của Enrollment trước khi đọc hoặc ghi tiến độ.

Tên trường chi tiết ngoài các ràng buộc và hành vi nêu trong SRS (như timestamp ghi danh/hoàn thành, trạng thái Enrollment, hoặc các trường nội dung của Course/Lesson) cần được owner chốt trong contract model trước khi tạo migration. Model Course/Lesson và migration thuộc owner Nhi; Enrollment/LessonProgress thuộc owner Trang.
