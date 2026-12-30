# Nhiệm vụ Tuần 3 — Giang Anh *(Thành viên bổ sung theo `DEC-008`)*

**Thời gian:** `04/01/2027 – 10/01/2027` *(Tuần 2/3 còn lại theo `DEC-006`, `DEC-008`, `DEC-010`)*  
**App phụ trách:** `ui`, `community`, `gamification` *(app mới)*  
**Issues Tuần 3 (`Milestone: Week 3`):** [#46](https://github.com/dongocphat007-ctrl/LearnHub/issues/46), [#35](https://github.com/dongocphat007-ctrl/LearnHub/issues/35), [#48](https://github.com/dongocphat007-ctrl/LearnHub/issues/48)

## 1. Hạn bàn giao bắt buộc trong Tuần 3

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **06/01** | Widget khung Chat AI nổi trên `base.html` (`#46` — P1) nối `POST /chatbot/ask/` của Phát, chạy mượt desktop + mobile. | Phát (`#5`), cả nhóm |
| **07/01** | Hỏi đáp (Q&A) dưới mỗi bài học (`#35`) trong app `community` kèm thông báo khi có câu trả lời mới. | Nhi (`courses`), Trang (`learning`) |
| **10/01** | App `backend/gamification/` (`#48`): XP idempotent, Cấp độ, Huy hiệu, Streak/Heatmap & Bảng xếp hạng tuần không lộ email. | Cả nhóm (Demo Tuần 3) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 04/01 — Thứ Tư 06/01 (`#46` — `REQ-UI-04`, P1 ưu tiên số 1):**
  - Thiết kế và gắn khung Chat AI nổi dùng chung trong `base.html` (kế thừa design tokens LearnHub theo `DEC-007`): mở/đóng được, hiển thị lịch sử hội thoại, trạng thái đang trả lời (loading), xử lý thân thiện khi API trả lỗi `401`/`429`/`500` hoặc timeout.
  - Phối hợp Phát nối vào API `POST /chatbot/ask/` đúng hạn **06/01**, đồng thời cập nhật hiển thị giá khuyến mãi bằng `get_effective_price(course)` của Phát (**07/01**) trên giao diện danh sách/chi tiết khóa học.
  - Mở PR `feature/ui-floating-chat-widget` vào `develop`.
- **Thứ Năm 07/01 (`#35` — `REQ-COURSE-06`):**
  - Bổ sung model `LessonQuestion` và `LessonAnswer` vào `backend/community/` (tạo migration `community.0002_*`, không đụng migration của `courses` hay `learning`).
  - Cưỡng chế quyền ở backend: chỉ học viên có `Enrollment` hiệu lực và giảng viên chủ khóa (`course.instructor == request.user`) được đặt câu hỏi/trả lời (người ngoài trả `403`); chỉ giảng viên chủ khóa mới được đánh dấu `is_resolved=True`.
  - Gọi `notifications.services.create_notification()` của Phát khi có câu trả lời mới.
  - Mở PR `feature/community-lesson-qa` vào `develop`.
- **Thứ Sáu 08/01 — Chủ nhật 10/01 (`#48` — `REQ-GAMI-01`, `REQ-GAMI-02`, `REQ-GAMI-03`):**
  - Tạo app mới `backend/gamification/` với models `UserXP`, `XPLog` (ràng buộc `UniqueConstraint` theo `(user, event_key)` chống cộng XP trùng), `Badge`, `UserBadge` (`UniqueConstraint(user, badge)`), `DailyActivity` / `StudyStreak`.
  - Cộng XP khi hoàn thành bài học hoặc quiz (cung cấp service `award_xp(user, event_key, points)` idempotent để `learning` của Trang gọi sạch — mỗi bài/quiz chỉ cộng đúng 1 lần); tính cấp độ theo ngưỡng cố định hiển thị ở trang hồ sơ.
  - Cấp huy hiệu tự động khi đạt điều kiện + gọi `create_notification()` khi nhận huy hiệu mới; `streak` tăng khi học liên tiếp và reset `0` khi bỏ qua ngày; biểu đồ heatmap hoạt động theo ngày.
  - Bảng xếp hạng tuần (reset đầu mỗi tuần): **chỉ hiển thị tên hiển thị (`display_name`) và ảnh đại diện (`avatar`), tuyệt đối không trả về hay hiển thị email**.
  - Mở PR `feature/gamification-xp-badges-leaderboard` vào `develop`.

## 3. Tiêu chí nghiệm thu (DoD)
- Chỉ Giang Anh tạo migration cho `community` và `gamification`.
- Test widget chat xử lý lỗi mạng/429/500 không vỡ UI; test Q&A chặn user chưa mua (403) và chặn học viên tự đánh dấu `is_resolved`; test cộng XP/huy hiệu lặp 2 lần chỉ tính 1 lần; test bảng xếp hạng khẳng định không chứa bất kỳ chuỗi email nào trong HTML/context.
