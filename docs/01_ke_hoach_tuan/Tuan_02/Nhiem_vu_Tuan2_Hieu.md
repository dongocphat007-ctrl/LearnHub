# Nhiệm vụ Tuần 2 — Nguyễn Phan Minh Hiếu

**Thời gian:** `28/12/2026 – 03/01/2027` *(Tuần 1/3 còn lại theo `DEC-006`)*  
**App phụ trách:** `orders`, `payments`  
**Issues Tuần 2 (`Milestone: Week 2`):** [#12](https://github.com/dongocphat007-ctrl/LearnHub/issues/12), [#13](https://github.com/dongocphat007-ctrl/LearnHub/issues/13), [#14](https://github.com/dongocphat007-ctrl/LearnHub/issues/14)

## 1. Hạn bàn giao bắt buộc (Mở khóa Tuần 3)

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **28/12** | Approve [PR #32](https://github.com/dongocphat007-ctrl/LearnHub/pull/32) (đã sửa đủ 7 góp ý) & chốt `DEC-001` (SePay + VietQR + giả lập webhook) với Phát; share Project Board cho nhóm. | Cả nhóm |
| **30/12** | Chuyển `CartItem.course_id` / `OrderItem.course_id` sang `ForeignKey("courses.Course", on_delete=models.PROTECT)` qua migration `orders.0002_*` (không sửa `0001_initial`). | Hiếu, Nhi, Trang |
| **03/01** | Luồng thanh toán QR + Webhook SePay xác nhận tự động, tạo `Enrollment` và phát signal `payments.signals.order_paid` idempotent. | Phát (`#7`), Nhi (`#37`), Trang (`#43`) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 28/12 — Thứ Ba 29/12 (`#12` — `REQ-ORDER-01`, lưu ý `DEC-007`):**
  - Lưu ý quy ước `DEC-007`: giao diện giỏ hàng/đơn hàng/thanh toán dùng trang riêng LearnHub kế thừa layout & design tokens chuẩn (không bê widget quản lý văn bản); người mua là **Học viên (nhân viên công ty có phòng ban, chức vụ)**, còn **Giảng viên thỉnh giảng** là chuyên gia bên ngoài dạy khóa học.
  - Tạo migration `orders.0002_*` nối FK trực tiếp tới `courses.Course` (đã có trên `develop`).
  - Viết `orders/services/cart_service.py` và views giỏ hàng: thêm, xóa, cập nhật; chặn khóa chưa `published`, chặn thêm trùng khóa, chặn khóa đã có `Enrollment` (chờ Trang bàn giao `Enrollment` 30/12 hoặc dùng helper interface dễ nối).
  - Mở PR `feature/orders-cart` vào `develop` kèm unit tests kiểm tra ownership giỏ hàng và chặn trùng/đã sở hữu.
- **Thứ Tư 30/12 — Thứ Năm 31/12 (`#13` — `REQ-ORDER-02`):**
  - Viết `orders/services/order_service.py`: tạo `Order` từ giỏ hàng trong `transaction.atomic()`, snapshot giá tại thời điểm mua (`OrderItem`), sinh mã đơn chỉ gồm chữ và số (`LHYYYYMMDDNNN`), đặt hạn hết hiệu lực **30 phút** cho đơn chưa thanh toán.
  - Xây dựng trang lịch sử đơn hàng chỉ truy vấn đơn thuộc `request.user` (cố xem đơn người khác trả 403/404).
  - Mở PR `feature/orders-checkout-history` vào `develop`.
- **Thứ Sáu 01/01 — Chủ nhật 03/01 (`#14` — `REQ-PAY-01`, `REQ-PAY-02`):**
  - Trang thanh toán VietQR: hiển thị mã QR, số tài khoản, số tiền chính xác, nội dung chuyển khoản là mã đơn `LH...`, trạng thái chờ thanh toán và tự cập nhật (polling/reload).
  - Endpoint Webhook SePay: kiểm tra API key trong header (sai khóa → 401/403), lưu `raw_response`, chống trùng theo `provider_transaction_id`, tách mã đơn và so khớp số tiền trong `transaction.atomic()` + `select_for_update()`.
  - Khi khớp: cập nhật `Payment` + `Order` = `paid`, tạo `learning.Enrollment` (gọi service của Trang) và bắn signal `order_paid` đúng 1 lần.
  - Mở PR `feature/payments-sepay-qr-webhook` vào `develop` kèm test replay webhook (bắn lặp 2 lần chỉ xử lý 1 lần), sai API key và lệch số tiền.

## 3. Tiêu chí nghiệm thu (DoD)
- Mọi thay đổi DB tạo migration mới (`0002_+`), không sửa `0001_initial`.
- Tất cả đường tiền/webhook dùng `transaction.atomic()` + `select_for_update()` + idempotency; chạy pass tests trên PostgreSQL 16.
