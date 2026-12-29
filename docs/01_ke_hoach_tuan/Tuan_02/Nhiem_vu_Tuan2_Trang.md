# Nhiệm vụ Tuần 2 — Huỳnh Thị Kim Trang

**Thời gian:** `28/12/2026 – 03/01/2027` *(Tuần 1/3 còn lại theo `DEC-006`, `DEC-008`, `DEC-010`)*  
**App phụ trách:** `learning` *(đã bàn giao `ui` `#42` & `community` `#45` sang Giang Anh theo `DEC-008` để tập trung 100% lõi học tập)*  
**Issues Tuần 2 (`Milestone: Week 2`):** [#43](https://github.com/dongocphat007-ctrl/LearnHub/issues/43), [#44](https://github.com/dongocphat007-ctrl/LearnHub/issues/44)

## 1. Hạn bàn giao bắt buộc (Mở khóa cả nhóm)

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **29/12** | Bàn giao nhanh cấu trúc `backend/ui/` (từ Tuần 1) cho Giang Anh tiếp quản `#42`. | Giang Anh (`#42`) |
| **30/12** | App `backend/learning/` với models + migration `learning.0001_initial`: `Enrollment` (unique `(user, course)`), `LessonProgress` (unique `(enrollment, lesson)`), `QuizAttempt`, `AttemptAnswer` (`REQ-RADAR-02`) + service `grant_enrollment(user, course)` idempotent. | Phát (`#12`, `#14`), Nhi (`#33`), Giang Anh (`#45`) |
| **03/01** | Hàm `learning/services.py::get_progress_percent(user, course)`, player học bài & luồng làm quiz tự động chấm. | Phát (`#5`), cả nhóm (Demo E2E Tuần 2) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 28/12 — Thứ Tư 30/12 (`#43` phần model — `REQ-LEARN-01`, `REQ-RADAR-02` ưu tiên số 1):**
  - Tạo app `backend/learning/`, đăng ký trong `settings.py`, định nghĩa 4 model cốt lõi: `Enrollment` (có cờ `is_active=True` để phục vụ thu hồi/mở lại quyền học khi hoàn tiền & mua lại), `LessonProgress`, `QuizAttempt`, `AttemptAnswer` khớp 100% ERD với `courses` của Nhi (`Course`, `Lesson`, `Quiz`, `Question`, `Choice`). *(Lưu ý: `CourseReview` và `Wishlist` chuyển sang app `community` của Giang Anh theo `DEC-008`, KHÔNG tạo trùng trong `learning`.)*
  - Tạo migration `learning.0001_initial`, đăng ký Django Admin, viết service `grant_enrollment(user, course)` (idempotent) và `get_progress_percent(user, course)` (trả `0` nếu khóa chưa có bài học).
  - **Mở PR `feature/learning-core-models` vào `develop` chậm nhất 30/12** để Phát nối `Enrollment` vào Giỏ hàng/Webhook SePay (`#12`, `#14`) và Giang Anh kiểm tra quyền đánh giá ở `#45`.
- **Thứ Năm 31/12 — Thứ Sáu 01/01 (`#43` phần player — `REQ-LEARN-02`, lưu ý `DEC-007` & `DEC-009`):**
  - Trang «Khóa học của tôi» (chỉ hiện khóa có `Enrollment(is_active=True)` của `request.user`; giao diện trang riêng kế thừa layout & design tokens LearnHub theo `DEC-007`, không dùng widget văn bản).
  - Player học bài (video YouTube `Video có sẵn` / lịch Google Meet `Học trực tiếp` / tài liệu), endpoint đánh dấu hoàn thành bài học (kiểm tra `lesson` thuộc đúng `course` của `enrollment`), thanh tiến độ dùng `get_progress_percent()`, chặn 403/redirect user chưa mua (trừ bài `is_preview=True`).
  - Mở PR `feature/learning-course-player` vào `develop`.
- **Thứ Bảy 02/01 — Chủ nhật 03/01 (`#44` — `REQ-LEARN-03`, `REQ-RADAR-02`):**
  - Luồng làm quiz sau bài học: chấm điểm tự động trên server, lưu `QuizAttempt` + từng `AttemptAnswer` (câu hỏi, đáp án chọn, đúng/sai, thời điểm làm để tính Radar ưu tiên lần gần nhất), hiển thị đáp án đúng & giải thích sau khi nộp.
  - Mở PR `feature/learning-quiz-attempt` vào `develop` kèm unit tests đầy đủ; hỗ trợ review PR `orders`/`payments` của Phát.

## 3. Tiêu chí nghiệm thu (DoD)
- Chỉ Trang tạo migration cho app `learning`; kiểm thử cả desktop & mobile cho trang «Khóa học của tôi», player và quiz.
- Có đầy đủ unit tests: chặn user chưa mua vào bài học/làm quiz (403), kiểm tra lệch `lesson-course`, tính `get_progress_percent` với 0 bài & 100%, lưu đủ `AttemptAnswer` đúng/sai.
