# Nhiệm vụ Tuần 3 — Đỗ Ngọc Phát (Nhóm trưởng)

**Thời gian:** `04/01/2027 – 10/01/2027` *(Tuần 2/3 còn lại theo `DEC-006`, `DEC-008`, `DEC-010`)*  
**App phụ trách:** `chatbot`, `notifications`, `core` **+ `orders`, `payments`** *(tiếp quản theo `DEC-010`)*  
**Issues Tuần 3 (`Milestone: Week 3`):** [#5](https://github.com/dongocphat007-ctrl/LearnHub/issues/5), [#6](https://github.com/dongocphat007-ctrl/LearnHub/issues/6), [#7](https://github.com/dongocphat007-ctrl/LearnHub/issues/7), [#8](https://github.com/dongocphat007-ctrl/LearnHub/issues/8), [#15](https://github.com/dongocphat007-ctrl/LearnHub/issues/15), [#16](https://github.com/dongocphat007-ctrl/LearnHub/issues/16), [#17](https://github.com/dongocphat007-ctrl/LearnHub/issues/17), [#18](https://github.com/dongocphat007-ctrl/LearnHub/issues/18)

## 1. Hạn bàn giao bắt buộc trong Tuần 3

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **06/01** | API `POST /chatbot/ask/` hoạt động ổn định (lịch sử `JSONField`, quota/ngày, fallback khi AI lỗi) để Giang Anh nối khung Chat UI. | Giang Anh (`#46`) |
| **07/01** | Hàm `orders/services/pricing_service.py::get_effective_price(course)` chuẩn hóa cho danh sách/chi tiết khóa học, giỏ hàng và đặt hàng. | Giang Anh (`ui`), Nhi (`courses`) |
| **08/01** | Hệ thống thông báo hoàn chỉnh (`Notification`, chuông đếm chưa đọc, đánh dấu đã đọc, email SMTP best-effort cho `order_paid` & duyệt khóa). | Nhi, Trang, Giang Anh |
| **10/01** | Hàm `payments/services/wallet_service.py::refund_to_wallet(order)` atomic + row lock + idempotent + hook thu hồi thu nhập giảng viên; merge `v0.3`. | Trang (`#51`), Giang Anh (`#37`) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 04/01 — Thứ Ba 05/01 (`#5` P1 — Chatbot tư vấn khóa & tra đơn):**
  - Dựng app `backend/chatbot/` với endpoint `POST /chatbot/ask/` gọi qua `core.ai_service.ask_ai()`.
  - Tư vấn khóa học (`REQ-AI-02`): nạp danh mục khóa thật từ `courses.services.get_published_courses()`, cấm bịa khóa ngoài DB, lưu lịch sử `JSONField`, báo rõ khi hết quota/ngày.
  - Tra cứu đơn hàng (`REQ-AI-03`): bắt buộc đăng nhập; chỉ truy vấn `orders.Order.objects.filter(user=request.user)`; chặn tra đơn user khác.
  - Mở PR `feature/chatbot-advisor-orders` vào `develop` trước **06/01** để Giang Anh nối `#46`.
- **Thứ Tư 06/01 — Thứ Năm 07/01 (Tiếp quản & sửa `#15`, `#16`, `#17` từ nhánh `PR #63`):**
  - Tạo nhánh từ `develop`, kế thừa phần Voucher/Đối soát/Combo/FlashSale từ `origin/feature/orders-payments-week3` (tách riêng `#19` Referral để lại đầu Tuần 4 theo `DEC-008`) và **sửa dứt điểm các lỗi đã audit:**
    1. Hoàn lại `Voucher.used_count` khi đơn chuyển sang `EXPIRED` hoặc `CANCELLED`.
    2. Chặn `approve_reconciliation` trên đơn đã `REFUNDED`/`CANCELLED` và bắt buộc Admin nhập `note`; dùng `@role_required("admin")`.
    3. Khóa quyền `simulate_sepay_webhook_view` (chỉ Admin hoặc đúng chủ đơn/chủ mã nạp) + chặn Open Redirect `next_url`.
    4. Trên `promotions.html`: đổi link `accounts:register` → `accounts:login` (`DEC-009`), thêm nút «Thêm vào giỏ» cho thẻ Flash Sale, ẩn Combo chứa khóa chưa `published`, báo rõ khi Flash Sale vừa hết giờ lúc checkout, truyền `applied_voucher_code` vào JSON `cart_add`/`cart_remove`; chuẩn hóa UI Dark Mode/responsive (`DEC-007`).
  - Bàn giao `get_effective_price(course)` đúng hạn **07/01**.
- **Thứ Sáu 08/01 (`#7` — Hoàn thiện Thông báo & SMTP + nối `#18` Ví LearnHub):**
  - Nối listener `notifications` cho `order_paid`, duyệt/từ chối khóa học, Q&A/đánh giá mới và huy hiệu mới; gửi email SMTP best-effort (lỗi SMTP chỉ log, không rollback thanh toán).
  - Kế thừa & sửa `#18` (`Wallet`, `WalletTopUp` mã `NAP...`, trả đơn bằng ví): siết regex `TOPUP_CODE_PATTERN` (`r"\b(NAP\d{8}[A-Za-z0-9]{6})\b"`), lưu `provider_transaction_id` khi nạp ví lệch tiền và **bổ sung xử lý đối soát `WalletTopUp` trong `approve_reconciliation`/`reject_reconciliation`** để Admin duyệt cộng ví hoặc từ chối được thật; bàn giao `refund_to_wallet(order)` trước **10/01** (đóng PR `#63` cũ).
- **Thứ Bảy 09/01 — Chủ nhật 10/01 (`#6` Lộ trình AI & `#8` Gia sư AI bài học):**
  - `#6` (`REQ-AI-04`): Form 4–5 câu hỏi, AI xếp lộ trình từ khóa học có thật trong DB, nút «Thêm tất cả vào giỏ» gọi trực tiếp `add_course_to_cart()`.
  - `#8` (`REQ-AI-05`): Gia sư AI trong trang học bài — xác minh `Enrollment` trước khi gọi `ask_ai()`, chỉ dùng tiêu đề/mô tả/tóm tắt bài đang xem, lạc đề trả «ngoài phạm vi bài này».
  - Review PR của Nhi, Trang, Giang Anh và chốt bản `v0.3`.

## 3. Tiêu chí nghiệm thu (DoD)
- Mọi tính năng AI đi qua `ask_ai()` có quota, cache, timeout, fallback; mọi luồng tiền/voucher/ví/hoàn tiền dùng `transaction.atomic()` + `select_for_update()` + idempotency.
- Đủ test: chặn tra đơn người khác, `DEBUG=False` chặn giả lập webhook, đối soát nạp ví lệch tiền, chặn approve đơn `REFUNDED`, hoàn lượt voucher khi đơn hết hạn, `refund_to_wallet` gọi lặp không cộng 2 lần.
