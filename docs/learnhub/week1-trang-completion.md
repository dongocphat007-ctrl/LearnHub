# Checklist tuần 1 — Huỳnh Thị Kim Trang

**Trạng thái:** Hoàn tất toàn bộ hạng mục Tuần 1 của Trang (`ui` & nền ERD `learning`), bao gồm các điểm khắc phục theo review PR `#32`.

| Hạng mục | Trạng thái | Bằng chứng / Ghi chú |
|---|---|---|
| Bộ Issues phạm vi Trang | Hoàn tất | Issue [#24](https://github.com/dongocphat007-ctrl/LearnHub/issues/24) (Week 1) và 11 backlog issues [#42](https://github.com/dongocphat007-ctrl/LearnHub/issues/42)–[#52](https://github.com/dongocphat007-ctrl/LearnHub/issues/52) gắn `@tranghuynhitwork-prog`, tổng hợp tại `docs/learnhub/week1-trang-issue-drafts.md`. |
| ERD Enrollment & LessonProgress | Hoàn tất | `docs/learnhub/architecture/erd-enrollment-progress.md` đã đồng bộ tên trường `Course.title`, `Course.thumbnail_url`, `Lesson.lesson_type` khớp với `backend/courses/models.py` của Nhi. |
| Base template & giao diện khung | Hoàn tất | `backend/templates/base.html`, `home.html`, `courses/course_list.html`, `courses/course_detail.html`, `static/css/learnhub.css`; đã sửa link auth header (`{% url 'accounts:register' %}` + nhánh `request.user.is_authenticated`). |
| View & xử lý trạng thái rỗng/an toàn | Hoàn tất | `backend/ui/views.py` đã thêm giá trị mặc định cho `learning_course` (tránh `StopIteration` HTTP 500) và guard `{% if learning_course %}` + `{% empty %}` trong `home.html`. |
| Kiểm tra Django & Unit Tests | Hoàn tất | `manage.py check` đạt 0 lỗi; `backend/ui/tests.py` đạt **6/6 tests OK** (cùng `courses`/`orders`/`payments` đạt **25/25 tests OK**). |
| Nối dữ liệu thật `courses.Course` + `SearchVector` | Theo lịch T2–T3 | Theo dõi ở issue [#42](https://github.com/dongocphat007-ctrl/LearnHub/issues/42) và chốt model `learning` ở [#43](https://github.com/dongocphat007-ctrl/LearnHub/issues/43). |
