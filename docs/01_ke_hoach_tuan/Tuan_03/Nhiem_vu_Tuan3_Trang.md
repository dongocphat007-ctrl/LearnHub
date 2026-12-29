# Nhiệm vụ Tuần 3 — Huỳnh Thị Kim Trang

**Thời gian:** `04/01/2027 – 10/01/2027` *(Tuần 2/3 còn lại theo `DEC-006`, `DEC-008`, `DEC-010`)*  
**App phụ trách:** `learning` *(Chat UI `#46` và Gamification `#48` đã chuyển sang Giang Anh theo `DEC-008`)*  
**Issues Tuần 3 (`Milestone: Week 3`):** [#47](https://github.com/dongocphat007-ctrl/LearnHub/issues/47), [#49](https://github.com/dongocphat007-ctrl/LearnHub/issues/49) *(+ bàn giao hàm `get_topic_mastery()` ngày 09/01)*

## 1. Hạn bàn giao bắt buộc trong Tuần 3

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **06/01** | Tính năng Ghi chú theo mốc video `VideoNote` (`#47`) + nối hook gọi `gamification.services.award_xp()` khi hoàn thành bài/quiz (khi Giang Anh bàn giao `#48`). | Giang Anh (`#48`) |
| **09/01** | Hàm `learning/services/radar_service.py::get_topic_mastery(user, course)` (0–100, `< 3` câu trả «chưa đủ dữ liệu», gộp quiz gần đây + mức nhớ flashcard của Nhi). | Nhi (`#38`), Phát (`REQ-RADAR-07`) |
| **10/01** | Chứng chỉ PDF kèm mã QR `/certificates/verify/<mã>/` (`#49`), hiển thị đúng thông tin nhân viên công ty (`StudentProfile` — `DEC-007`). | Cả nhóm (Demo Tuần 3) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 04/01 — Thứ Tư 06/01 (`#47` — `REQ-LEARN-06`):**
  - Model `VideoNote` (`user`, `lesson`, `timestamp_seconds`, `content`, `created_at`) trong `learning` (migration `learning.0002_*`).
  - Trong player video: bấm «Ghi chú» lấy đúng giây hiện tại, lưu nội dung; bấm vào ghi chú video nhảy tới đúng mốc giây; trang tổng hợp ghi chú theo từng khóa chỉ trả ghi chú thuộc `request.user` (cố xem/sửa/xóa ghi chú người khác trả 403/404).
  - Mở PR `feature/learning-video-notes` vào `develop`.
- **Thứ Năm 07/01 — Thứ Sáu 08/01 (`get_topic_mastery` — `REQ-RADAR-03`):**
  - Xây dựng service `learning/services/radar_service.py::get_topic_mastery(user, course)` kết hợp `QuizAttempt`/`AttemptAnswer` (ưu tiên lần làm gần nhất theo từng câu/chủ đề) + dữ liệu mức nhớ flashcard theo `Topic` do Nhi bàn giao (`08/01`).
  - Đảm bảo quy tắc SRS: mỗi `Topic` có điểm `0–100`; topic có dưới `3` câu/lượt trả trạng thái «chưa đủ dữ liệu» (không bịa số điểm).
- **Thứ Bảy 09/01 — Chủ nhật 10/01 (`#49` — `REQ-GAMI-04` & bàn giao `get_topic_mastery()`):**
  - Bàn giao chính thức `get_topic_mastery(user, course)` chậm nhất **09/01** để Nhi làm `#38` và Phát làm `REQ-RADAR-07`.
  - Chứng chỉ PDF + mã QR (`#49`): chỉ cấp khi `get_progress_percent(user, course) == 100`, mỗi `Enrollment` đúng 1 `Certificate` (`OneToOne`), xuất PDF có mã QR trỏ về trang công khai `/certificates/verify/<mã>/` (hiện họ tên học viên, thông tin phòng ban/chức vụ công ty nếu có theo `DEC-007`, tên khóa học, ngày cấp; mã không tồn tại báo «không hợp lệ»).
  - Cập nhật thư viện PDF/QR vào `requirements.txt` và mở PR `feature/learning-certificate-qr-and-mastery` vào `develop`; review PR `orders`/`payments` của Phát.

## 3. Tiêu chí nghiệm thu (DoD)
- Test `VideoNote` chặn truy cập ghi chú người khác (403/404) và chặn user chưa mua khóa; test chứng chỉ chặn `< 100%`, idempotent 1 `Enrollment` = 1 `Certificate`, verify mã hợp lệ & không hợp lệ; test `get_topic_mastery` nhánh `< 3` câu vs `>= 3` câu.
