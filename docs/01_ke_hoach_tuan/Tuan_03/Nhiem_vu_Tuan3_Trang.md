# Nhiệm vụ Tuần 3 — Huỳnh Thị Kim Trang

**Thời gian:** `04/01/2027 – 10/01/2027` *(Tuần 2/3 còn lại theo `DEC-006`)*  
**App phụ trách:** `learning`, `ui`, templates & static  
**Issues Tuần 3 (`Milestone: Week 3`):** [#46](https://github.com/dongocphat007-ctrl/LearnHub/issues/46), [#47](https://github.com/dongocphat007-ctrl/LearnHub/issues/47), [#48](https://github.com/dongocphat007-ctrl/LearnHub/issues/48), [#49](https://github.com/dongocphat007-ctrl/LearnHub/issues/49) *(+ bàn giao hàm `get_topic_mastery()` ngày 09/01)*

## 1. Hạn bàn giao bắt buộc trong Tuần 3

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **06/01** | Widget khung Chat AI trên `base.html` (`#46` — P1) nối `/chatbot/ask/` của Phát, chạy mượt desktop + mobile. | Phát (`#5`), cả nhóm |
| **09/01** | Hàm `learning/services/radar_service.py::get_topic_mastery(user, course)` (0–100, `< 3` câu trả «chưa đủ dữ liệu», gộp quiz gần đây + flashcard). | Nhi (`#38`), Phát (`REQ-RADAR-07`) |
| **10/01** | Gamification (XP/Cấp độ/Huy hiệu/Streak/Heatmap/Leaderboard) & Chứng chỉ PDF kèm mã QR `/certificates/verify/<mã>/`. | Cả nhóm (Demo Tuần 3) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 04/01 — Thứ Tư 06/01 (`#46` — `REQ-UI-04` P1 & `#47` — `REQ-LEARN-06`):**
  - `#46` (P1 ưu tiên số 1): Thiết kế và gắn khung Chat AI nổi trong `base.html` — mở/đóng được, hiển thị lịch sử hội thoại, trạng thái đang trả lời (loading), xử lý lỗi thân thiện khi API 500/429/401/timeout; nối vào `/chatbot/ask/` của Phát ngày **06/01**.
  - `#47`: Tính năng «Ghi chú» theo mốc thời gian video (`VideoNote` với `timestamp_seconds`): bấm ghi chú lấy giây hiện tại, bấm vào ghi chú video nhảy đúng mốc, xem toàn bộ ghi chú theo khóa (scope đúng `request.user`).
  - Mở PR `feature/ui-chat-widget-and-video-notes` vào `develop`.
- **Thứ Năm 07/01 — Thứ Sáu 08/01 (`#48` — `REQ-GAMI-01`, `REQ-GAMI-02`, `REQ-GAMI-03`):**
  - Cộng XP khi hoàn thành bài học/quiz theo cơ chế idempotent (mỗi bài/quiz chỉ cộng XP đúng 1 lần), tính cấp độ theo ngưỡng cố định hiển thị ở hồ sơ.
  - Huy hiệu (`Badge`/`UserBadge`) + gọi `create_notification()` khi nhận huy hiệu mới; `streak` ngày học (tăng khi học liên tiếp, reset 0 khi bỏ ngày) + biểu đồ heatmap hoạt động.
  - Bảng xếp hạng theo tuần (reset mỗi tuần): chỉ hiện tên hiển thị & ảnh đại diện, **tuyệt đối không lộ email**.
  - Mở PR `feature/learning-gamification` vào `develop`.
- **Thứ Bảy 09/01 (`get_topic_mastery` + `#49` — `REQ-GAMI-04`):**
  - Xây dựng và bàn giao service `get_topic_mastery(user, course)` (`REQ-RADAR-03`) kết hợp `QuizAttempt`/`AttemptAnswer` (ưu tiên lần làm gần đây) + dữ liệu flashcard của Nhi (topic `< 3` câu trả trạng thái «chưa đủ dữ liệu»).
  - Chứng chỉ PDF + mã QR (`#49`): chỉ cấp khi `get_progress_percent(user, course) == 100`, mỗi `Enrollment` đúng 1 `Certificate` (`OneToOne`), xuất PDF có mã QR trỏ về trang công khai `/certificates/verify/<mã>/` (hiện tên, khóa học, ngày cấp; mã không tồn tại báo «không hợp lệ»).
- **Chủ nhật 10/01 (Hoàn thiện PR & Demo Tuần 3):**
  - Mở PR `feature/learning-certificate-qr-and-mastery` vào `develop`, kiểm tra responsive 2 kích thước màn hình (máy tính + điện thoại) cho toàn bộ trang mới, cập nhật thư viện PDF/QR vào `requirements.txt`.

## 3. Tiêu chí nghiệm thu (DoD)
- Test cộng XP/huy hiệu không trùng khi đánh dấu lại bài học; test bảng xếp hạng không chứa email; test chứng chỉ chặn `< 100%` và verify mã hợp lệ/không hợp lệ; test `get_topic_mastery` nhánh `< 3` câu vs `>= 3` câu.
