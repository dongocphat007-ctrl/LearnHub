# Nhiệm vụ Tuần 2 — Huỳnh Thị Kim Trang

**Thời gian:** `28/12/2026 – 03/01/2027` *(Tuần 1/3 còn lại theo `DEC-006`)*  
**App phụ trách:** `learning`, `ui`, templates & static  
**Issues Tuần 2 (`Milestone: Week 2`):** [#43](https://github.com/dongocphat007-ctrl/LearnHub/issues/43), [#42](https://github.com/dongocphat007-ctrl/LearnHub/issues/42), [#44](https://github.com/dongocphat007-ctrl/LearnHub/issues/44), [#45](https://github.com/dongocphat007-ctrl/LearnHub/issues/45)

## 1. Hạn bàn giao bắt buộc (Mở khóa cả nhóm)

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **30/12** | App `backend/learning/` với models + migration `learning.0001_initial`: `Enrollment` (unique `(user, course)`), `LessonProgress` (unique `(enrollment, lesson)`), `QuizAttempt`, `AttemptAnswer` (`REQ-RADAR-02`) + service cấp quyền `grant_enrollment(user, course)`. | Hiếu (`#12`, `#14`), Nhi (`#33`) |
| **03/01** | Hàm `learning/services.py::get_progress_percent(user, course)` + nối dữ liệu thật `courses.Course` với `SearchVector` trên giao diện công khai. | Phát (`#5`), Hiếu, cả nhóm (Demo E2E Tuần 2) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 28/12 — Thứ Tư 30/12 (`#43` phần model — `REQ-LEARN-01`, `REQ-RADAR-02` ưu tiên số 1):**
  - Tạo app `backend/learning/`, đăng ký trong `settings.py`, định nghĩa model `Enrollment`, `LessonProgress`, `QuizAttempt`, `AttemptAnswer`, `CourseReview`, `Wishlist` khớp 100% ERD đã đồng bộ với `courses` của Nhi (`Course`, `Lesson`, `Quiz`, `Question`, `Choice`).
  - Tạo migration `learning.0001_initial`, đăng ký Django Admin, viết service `grant_enrollment(user, course)` (idempotent) và `get_progress_percent(user, course)` (trả `0` nếu khóa chưa có bài học).
  - **Mở PR `feature/learning-core-models` vào `develop` chậm nhất 30/12** để Hiếu gắn `Enrollment` vào Giỏ hàng & Webhook SePay.
- **Thứ Năm 31/12 (`#42` — `REQ-UI-01`, `REQ-UI-02`, `REQ-UI-03`, lưu ý `DEC-007`):**
  - **Quy chuẩn layout (`DEC-007`):** Chỉ kế thừa phong cách khung layout & design tokens từ bộ Quản lý văn bản (`src/styles/global.css`, `tailwind.config.js`) cho **các trang riêng của LearnHub** — tuyệt đối không bê menu/widget văn bản vào giao diện.
  - Thay mảng cứng `COURSES` trong `backend/ui/views.py` bằng `get_published_courses()` của Nhi; ở trang chi tiết khóa học hiển thị thông tin **Giảng viên thỉnh giảng** từ `InstructorProfile` (bằng cấp, trình độ, chứng chỉ, kinh nghiệm, tiểu sử); thông tin học viên hiển thị đúng **nhân viên công ty (phòng ban, chức vụ)** từ `StudentProfile`.
  - Cài đặt tìm kiếm full-text PostgreSQL (`SearchVector('title', 'short_description', 'description')`), lọc danh mục/khoảng giá, phân trang và thông báo rỗng thân thiện; cập nhật link đăng nhập/đăng xuất trong `base.html` khớp `/accounts/login/` của Phát.
  - Mở PR `feature/ui-real-courses-search` vào `develop`.
- **Thứ Sáu 01/01 — Thứ Bảy 02/01 (`#43` phần player & `#44` — `REQ-LEARN-02`, `REQ-LEARN-03`):**
  - Trang «Khóa học của tôi» (chỉ hiện khóa có `Enrollment` của `request.user`), player học bài (video/tài liệu), endpoint đánh dấu hoàn thành bài học (kiểm tra `lesson` thuộc đúng `course` của `enrollment`) và thanh tiến độ dùng `get_progress_percent()`.
  - Luồng làm quiz sau bài học: chấm điểm tự động trên server, lưu `QuizAttempt` + từng `AttemptAnswer` (câu hỏi, đáp án chọn, đúng/sai, thời điểm), hiển thị đáp án đúng & giải thích sau khi nộp.
  - Mở PR `feature/learning-player-and-quiz` vào `develop`.
- **Chủ nhật 03/01 (`#45` — `REQ-LEARN-04`, `REQ-LEARN-05`):**
  - Đánh giá sao (1–5) & bình luận: chỉ học viên đã mua mới đánh giá được, mỗi người 1 đánh giá/khóa (được sửa), cập nhật điểm trung bình ngay và gọi `create_notification()` cho giảng viên.
  - Wishlist: toggle thêm/bỏ bằng 1 thao tác, trang yêu thích chỉ hiện khóa của mình, gắn nhãn «đã sở hữu» nếu đã có `Enrollment`.
  - Mở PR `feature/learning-reviews-wishlist` vào `develop`.

## 3. Tiêu chí nghiệm thu (DoD)
- Chỉ Trang tạo migration cho app `learning`; kiểm thử cả desktop & mobile cho mọi trang mới.
- Có đầy đủ unit tests: chặn user chưa mua vào bài học/làm quiz/đánh giá (403), kiểm tra lệch `lesson-course`, tính `get_progress_percent` với 0 bài & 100%, test `SearchVector` trên PostgreSQL 16.
