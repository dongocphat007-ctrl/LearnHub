# Nhiệm vụ Tuần 3 — Nguyễn Phan Minh Hiếu

**Thời gian:** `04/01/2027 – 10/01/2027` *(Tuần 2/3 còn lại theo `DEC-006`)*  
**App phụ trách:** `orders`, `payments`  
**Issues Tuần 3 (`Milestone: Week 3`):** [#15](https://github.com/dongocphat007-ctrl/LearnHub/issues/15), [#16](https://github.com/dongocphat007-ctrl/LearnHub/issues/16), [#17](https://github.com/dongocphat007-ctrl/LearnHub/issues/17), [#18](https://github.com/dongocphat007-ctrl/LearnHub/issues/18), [#19](https://github.com/dongocphat007-ctrl/LearnHub/issues/19)

## 1. Hạn bàn giao bắt buộc trong Tuần 3

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **07/01** | Hàm `orders/services/pricing_service.py::get_effective_price(course)` dùng chung cho trang danh sách/chi tiết khóa học, giỏ hàng và đặt hàng. | Trang (`ui`), Nhi (`courses`) |
| **10/01** | Hàm `payments/services/wallet_service.py::refund_to_wallet(order)` chạy trong `transaction.atomic()` + khóa dòng + idempotent (chống hoàn trùng). | Trang (`#51` — `REQ-PAY-07` đầu Tuần 4) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 04/01 — Thứ Ba 05/01 (`#15` & `#16` — P1 ưu tiên số 1):**
  - `#15` (`REQ-ORDER-03`, `REQ-ORDER-04`): Áp mã `Voucher` ở giỏ hàng (%, giảm tối đa, hạn dùng, lượt dùng); trừ `used_count` trong `transaction.atomic()` + `select_for_update()` chống vượt lượt khi race condition; tự động cộng giảm học bổng cho email `.edu.vn` theo trần cấu hình.
  - `#16` (`REQ-PAY-03`, `REQ-PAY-04`): Chuyển thiếu/thừa hoặc sai nội dung → đưa đơn vào trạng thái `needs_reconciliation`; trang Admin xem danh sách đối soát, xác nhận hoặc từ chối thủ công có ghi `PaymentReconciliationLog`; lệnh/nút giả lập webhook **chỉ bật khi `DEBUG=True`** và đi qua đúng cùng service xử lý webhook thật.
  - Mở PR `feature/orders-voucher-and-reconciliation` vào `develop`.
- **Thứ Tư 06/01 — Thứ Năm 07/01 (`#17` — `REQ-ORDER-05`):**
  - Triển khai `Combo` (nhiều khóa giá ưu đãi) và `FlashSale` (khóa, giá sale, thời gian bắt đầu/kết thúc, tự quay về giá gốc khi hết giờ + đồng hồ đếm ngược).
  - Chuẩn hóa mọi nơi tính giá đều gọi `get_effective_price(course)`.
  - Mở PR `feature/orders-combo-flashsale` vào `develop`.
- **Thứ Sáu 08/01 — Thứ Bảy 09/01 (`#18` — `REQ-PAY-05`, `REQ-PAY-06` + contract `PAY-07`):**
  - Nạp tiền vào Ví LearnHub qua chuyển khoản với mã nạp `NAP...`; webhook khớp mã và số tiền cộng số dư đúng 1 lần, ghi `WalletTransaction`.
  - Thanh toán đơn bằng số dư ví trong `transaction.atomic()` + `select_for_update()` (chặn số dư âm, trừ ví và hoàn tất đơn cùng transaction, tạo `Enrollment` + bắn `order_paid`).
  - **Hoàn thiện & bàn giao `refund_to_wallet(order)`** (cộng tiền hoàn về ví + ghi `WalletTransaction` + idempotency key chống hoàn lần 2).
  - Mở PR `feature/payments-wallet-and-refund-api` vào `develop`.
- **Chủ nhật 10/01 (`#19` — `REQ-ORDER-06`):**
  - Chương trình giới thiệu bạn bè: mỗi user có mã referral; bạn mới đăng ký qua mã và thanh toán thành công đơn đầu tiên → cả hai nhận voucher; chặn tự giới thiệu và lạm dụng lặp lại.
  - Mở PR `feature/orders-referral` vào `develop`.

## 3. Tiêu chí nghiệm thu (DoD)
- Toàn bộ thay đổi tiền/voucher/ví/hoàn tiền dùng `transaction.atomic()` + `select_for_update()` + idempotency.
- Có test kiểm tra `DEBUG=False` chặn giả lập webhook, test race/hết lượt voucher, test ví không bao giờ âm, test `refund_to_wallet` gọi lặp không cộng tiền 2 lần.
