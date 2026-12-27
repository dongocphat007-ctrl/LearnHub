# Nhiệm vụ Tuần 4 — Nguyễn Phan Minh Hiếu

**Thời gian:** `11/01/2027 – 17/01/2027` *(Tuần 3/3 còn lại — Đóng băng 14/01, Báo cáo & Demo `v1.0`)*  
**App phụ trách:** `orders`, `payments`, báo cáo module & kiểm thử hồi quy  
**Issues Tuần 4 (`Milestone: Week 4`):** [#20](https://github.com/dongocphat007-ctrl/LearnHub/issues/20), [#21](https://github.com/dongocphat007-ctrl/LearnHub/issues/21)

## 1. Mốc cứng trong Tuần 4

| Mốc | Nội dung bắt buộc |
|---|---|
| **13/01** | Hoàn thiện `#20` (Hóa đơn PDF, Lịch sử giao dịch xuất Excel & Biểu đồ doanh thu Chart.js) và phối hợp Trang kiểm thử tích hợp `refund_to_wallet(order)` cho `#51`. |
| **23:59 Thứ Năm 14/01** | **ĐÓNG BĂNG TÍNH NĂNG (Feature Freeze)** & nộp phần báo cáo module (`orders`, `payments`) cho Trang theo `Cau_truc_bao_cao_do_an.md`. |
| **15/01 – 17/01** | **Không thêm chức năng mới.** Chỉ sửa lỗi regression, kiểm tra chéo với Nhi, tổng duyệt demo luồng thanh toán/ví/hoàn tiền. |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 11/01 — Thứ Ba 12/01 (`#20` — `REQ-PAY-08`, `REQ-PAY-09`, `REQ-PAY-10`, P2 ưu tiên số 1):**
  - Hóa đơn PDF (`REQ-PAY-08`): chỉ đơn `paid` mới xuất được; gồm mã đơn, khóa học, giá, giảm giá, ngày thanh toán; chỉ chủ đơn và Admin tải được (người khác trả 403).
  - Trang Admin lịch sử giao dịch & xuất Excel (`REQ-PAY-09`): lọc theo trạng thái và phương thức (SePay / Ví); xuất Excel khớp chính xác bộ lọc và khớp dữ liệu `Payment` trong CSDL.
  - Biểu đồ doanh thu Chart.js (`REQ-PAY-10`): theo ngày/tuần/tháng; chỉ tính đơn đã thanh toán và **trừ đơn đã hoàn tiền**.
  - Mở PR `feature/payments-invoice-excel-revenue` vào `develop`.
- **Thứ Tư 13/01 — Thứ Năm 14/01 (`#21` — `REQ-ORDER-07` P3 & Báo cáo module):**
  - Hỗ trợ Trang test tích hợp `refund_to_wallet(order)` trong luồng hoàn tiền thông minh (`#51`).
  - Sau khi toàn bộ P1/P2 của `orders`/`payments` đã xanh: triển khai `#21` (mua tặng khóa học qua email, sinh mã nhận quà dùng 1 lần; chỉ khi người nhận đăng nhập và kích hoạt mới cấp `Enrollment`).
  - Mở PR `feature/orders-gift-code` vào `develop` trước **23:59 ngày 14/01**; nộp phần báo cáo module cho Trang.
- **Thứ Sáu 15/01 — Chủ nhật 17/01 (Regression & Tổng duyệt Demo):**
  - Chạy regression toàn bộ kịch bản tiền (giỏ hàng, voucher, SePay webhook replay, đối soát, ví, hoàn tiền, hóa đơn PDF/Excel) trên PostgreSQL 16; sửa mọi bug phát sinh qua PR `fix/...`.
  - Tham gia tổng duyệt demo và kiểm tra slide phần Thanh toán & Đơn hàng.

## 3. Tiêu chí nghiệm thu (DoD)
- Test phân quyền tải hóa đơn PDF (chặn user khác 403, chặn đơn chưa thanh toán), test doanh thu trừ đúng đơn hoàn tiền, test gift code dùng đúng 1 lần, cập nhật thư viện PDF/Excel vào `requirements.txt`.
