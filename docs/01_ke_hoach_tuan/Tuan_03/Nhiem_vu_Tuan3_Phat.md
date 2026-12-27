# Nhiệm vụ Tuần 3 — Đỗ Ngọc Phát (Nhóm trưởng)

**Thời gian:** `04/01/2027 – 10/01/2027` *(Tuần 2/3 còn lại theo `DEC-006`)*  
**App phụ trách:** `chatbot`, `notifications`, `core`  
**Issues Tuần 3 (`Milestone: Week 3`):** [#5](https://github.com/dongocphat007-ctrl/LearnHub/issues/5), [#6](https://github.com/dongocphat007-ctrl/LearnHub/issues/6), [#7](https://github.com/dongocphat007-ctrl/LearnHub/issues/7), [#8](https://github.com/dongocphat007-ctrl/LearnHub/issues/8)

## 1. Hạn bàn giao bắt buộc trong Tuần 3

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **06/01** | API `POST /chatbot/ask/` hoạt động ổn định (kèm lịch sử `JSONField`, quota/ngày, fallback khi AI lỗi) để Trang nối khung Chat UI. | Trang (`#46`) |
| **08/01** | Hệ thống thông báo hoàn chỉnh (`Notification`, biểu tượng chuông đếm chưa đọc, đánh dấu đã đọc, gửi email SMTP best-effort cho `order_paid` & duyệt khóa). | Hiếu, Nhi, Trang |
| **10/01** | Merge bản ổn định cuối Tuần 3 (`develop` → `main`, `v0.3`) & họp rà soát phạm vi P3 cho 4 ngày đầu Tuần 4. | Cả nhóm |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 04/01 — Thứ Tư 06/01 (`#5` — `REQ-AI-02`, `REQ-AI-03`, P1 ưu tiên số 1):**
  - Dựng app `backend/chatbot/` với endpoint `/chatbot/ask/` gọi qua `core.ai_service.ask_ai()`.
  - Tư vấn khóa học (`REQ-AI-02`): nạp danh mục khóa thật từ `courses.services.get_published_courses()`, cấm bot bịa khóa không có trong CSDL, lưu lịch sử hội thoại bằng `JSONField`, báo rõ khi vượt hạn mức lượt/ngày.
  - Tra cứu đơn hàng (`REQ-AI-03`): bắt buộc đăng nhập; chỉ truy vấn `orders.Order.objects.filter(user=request.user)`; từ chối mọi yêu cầu tra đơn của user khác.
  - Mở PR `feature/chatbot-advisor-orders` vào `develop` chậm nhất **06/01** để Trang nối `#46`.
- **Thứ Năm 07/01 — Thứ Sáu 08/01 (`#7` — `REQ-NOTI-01`, `REQ-NOTI-02`):**
  - Hoàn thiện app `backend/notifications/`: model `Notification`, `create_notification(user, title, link)`, nối listener cho `order_paid`, duyệt/từ chối khóa học, bình luận/Q&A mới và huy hiệu mới.
  - Gắn biểu tượng chuông + badge đếm số chưa đọc + đánh dấu đã đọc (scope đúng `request.user`).
  - Cấu hình gửi email SMTP best-effort khi thanh toán thành công và khóa được duyệt (lỗi SMTP ghi log, không rollback nghiệp vụ chính).
  - Mở PR `feature/notifications-inapp-email` vào `develop`.
- **Thứ Bảy 09/01 (`#6` — `REQ-AI-04`):**
  - Trang lập lộ trình học cá nhân hóa: form 4–5 câu hỏi (mục tiêu, trình độ, thời gian/tuần), AI xếp thứ tự danh sách khóa thật từ DB, kèm nút «Thêm tất cả vào giỏ» gọi service giỏ hàng của Hiếu.
  - Mở PR `feature/chatbot-learning-roadmap` vào `develop`.
- **Chủ nhật 10/01 (`#8` — `REQ-AI-05` & Review cuối tuần):**
  - Gia sư AI trong trang học bài: xác minh quyền `Enrollment` trước khi gọi `ask_ai()`, prompt chỉ lấy tiêu đề/mô tả/tóm tắt của bài đang xem, câu hỏi lạc đề trả «ngoài phạm vi bài này».
  - Mở PR `feature/chatbot-lesson-tutor` vào `develop`, review PR của nhóm và chốt demo Tuần 3 (`v0.3`).

## 3. Tiêu chí nghiệm thu (DoD)
- Mọi tính năng AI đi qua `ask_ai()` có quota, cache, timeout và fallback; key chỉ lấy từ `.env`.
- Test chặn tra đơn người khác, test người chưa đăng nhập, test vượt quota, test lỗi SMTP không làm hỏng luồng thanh toán/duyệt khóa.
