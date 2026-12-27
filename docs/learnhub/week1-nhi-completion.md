# Checklist tuần 1 — Nguyễn Thị Yến Nhi

**Trạng thái:** Hoàn tất toàn bộ hạng mục Tuần 1 của module `courses` (gồm cả bản vá chống trùng `slug` và ràng buộc `uniq_topic_course_slug` theo review PR `#32`).

| Hạng mục | Trạng thái | Bằng chứng / Ghi chú |
|---|---|---|
| 10 Milestones (`Week 1` → `Week 10`) | Hoàn tất | Đã tạo đủ 10 milestones trên `dongocphat007-ctrl/LearnHub` khớp lộ trình 10 tuần (`DEC-002`). |
| Labels & bộ Issue phạm vi Nhi | Hoàn tất | Đã tạo đủ bộ nhãn chuẩn (`module:courses`, `module:learning`, `module:ui`, `module:ops`, `type:bug`, `type:decision`, `type:test`, `status:blocked`) và **13 GitHub Issues (`#26`–`#30`, `#33`–`#40`)** gán `@nhi150807-blip`, liên kết đầy đủ tại `docs/learnhub/week1-nhi-issue-drafts.md`. |
| ERD Course / Section / Lesson / Topic / Quiz | Hoàn tất | `docs/learnhub/architecture/erd-course-lesson-quiz.md` (8 bảng thuộc `courses`, rõ ranh giới ownership với `orders` của Hiếu và `learning`/`QuizAttempt` của Trang). |
| Khung model, constraints & migrations | Hoàn tất | `backend/courses/models.py`, `0001_initial.py` và `0002_topic_uniq_topic_course_slug.py` (không sửa migration `0001` đã merge; tự chống trùng `slug` hậu tố `-2`, `-3` cho `Category`, `Course`, `Topic` và thêm `UniqueConstraint(course, slug)` trên `Topic`). |
| Django Admin | Hoàn tất | `backend/courses/admin.py` đăng ký đủ 8 model kèm inline (`TopicInline`, `SectionInline`, `LessonInline`, `ChoiceInline`). |
| Kiểm tra Django & Unit Tests | Hoàn tất | `manage.py check` đạt 0 lỗi; `makemigrations --check --dry-run` sạch; `manage.py test courses` đạt **10/10 tests OK** (gồm cả test chống trùng `slug` và `uniq_topic_course_slug`). |
