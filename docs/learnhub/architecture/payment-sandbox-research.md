# Khảo sát Sandbox Thanh toán & Đề xuất chốt `DEC-001` — LearnHub

> **Người thực hiện:** Nguyễn Phan Minh Hiếu (Owner `orders`, `payments`)
> **Mục tiêu:** Khảo sát các phương án sandbox thanh toán phổ biến tại Việt Nam (SePay + VietQR, VNPay Sandbox, MoMo Sandbox) để nhóm thống nhất phương án tích hợp cho Tuần 4–5 và giải quyết mâu thuẫn **`DEC-001`** trong `docs/04_quy_trinh_nhom/DECISIONS_CAN_CHOT.md`.

---

## 1. Bối cảnh mâu thuẫn (`DEC-001`)

- **Kế hoạch tuần** có đề cập chung: VNPay / MoMo / VietQR.
- **SRS (`EPIC-PAY`)** quy định rất cụ thể cho **SePay + chuyển khoản QR**:
  - `REQ-PAY-01`: Hiện mã QR, số tài khoản, số tiền và nội dung chuyển khoản là mã đơn (chỉ chữ và số, dạng `LH20261219001`), tự cập nhật trạng thái khi đơn được xác nhận.
  - `REQ-PAY-02`: Webhook từ **SePay**, kiểm tra API key trong header, chống xử lý trùng mã giao dịch SePay, lưu `Payment.raw_response`, tách mã đơn từ nội dung chuyển khoản.
  - `REQ-PAY-03`: Giao dịch chuyển thiếu/thừa/sai nội dung vào trạng thái `needs_reconciliation` để Admin đối soát thủ công.
  - `REQ-PAY-04`: Nút/lệnh giả lập webhook chỉ bật khi `DEBUG=True`, gọi cùng hàm xử lý với webhook thật.
  - `REQ-PAY-05`: Nạp ví bằng chuyển khoản với nội dung `NAP` + mã nạp.

---

## 2. So sánh các lựa chọn Sandbox / Cổng thanh toán

| Tiêu chí | **SePay + VietQR** | **VNPay Sandbox** | **MoMo Sandbox** |
|---|---|---|---|
| **Trải nghiệm thanh toán** | Quét mã VietQR trực tiếp trên trang thanh toán (`qr.sepay.vn/img?...`), không rời website | Redirect sang trang VNPay, nhập thẻ ATM/Visa test + OTP `123456` | Redirect sang cổng MoMo / mở MoMo Test App |
| **Cơ chế xác thực Webhook / IPN** | Header `Authorization: Apikey <API_KEY>` (hỗ trợ thêm HMAC-SHA256 / OAuth2) | Ký tham số bằng **HMAC-SHA512** (`vnp_SecureHash` dùng `HashSecret`) | Ký JSON request/IPN bằng **HMAC-SHA256** (`secretKey`) |
| **Phản hồi Webhook/IPN** | HTTP 200 `{"success": true}` trong 30s | HTTP 200 `{"RspCode": "00", "Message": "Confirm Success"}` | HTTP 204 / JSON xác nhận theo `resultCode` |
| **Môi trường test / Sandbox** | Dùng tài khoản SePay + tính năng test webhook trên dashboard hoặc **giả lập webhook local khi `DEBUG=True`** (`REQ-PAY-04`). Test chuyển khoản thật cần tài khoản ngân hàng liên kết (có thể test 2.000đ). | Có sẵn portal `sandbox.vnpayment.vn`, thẻ test NCB (`9704198526191432198`, OTP `123456`), không tốn tiền thật. | Có sẵn endpoint `test-payment.momo.vn/v2/gateway/api/create` + bộ test key (`partnerCode`, `accessKey`, `secretKey`) + MoMo Test App. |
| **Kiểm thử local (localhost)** | Cần ngrok/Cloudflare Tunnel nếu nhận webhook thật; **không cần internet/ngân hàng** nếu dùng giả lập `DEBUG=True` theo `REQ-PAY-04`. | `ReturnUrl` chạy được localhost; `IPN URL` bắt buộc public HTTPS (ngrok). | `redirectUrl` chạy localhost; `ipnUrl` bắt buộc public HTTPS (ngrok). |
| **Hỗ trợ chuyển thiếu/thừa & nạp ví `NAP...`** | **Tự nhiên và khớp 100% SRS** (`REQ-PAY-01`–`05`) | Không phù hợp mô hình chuyển thiếu/thừa tự do (cổng cố định số tiền) | Không phù hợp mô hình chuyển thiếu/thừa tự do |
| **Độ khớp với SRS LearnHub** | **Khớp 100%** (tất cả `REQ-PAY-01`..`05`, `09`) | Cần sửa lại nhiều acceptance trong SRS | Cần sửa lại nhiều acceptance trong SRS |

---

## 3. Chi tiết kỹ thuật SePay + VietQR (chuẩn bị cho Tuần 4–5)

### 3.1. Tạo URL mã VietQR động
```text
https://qr.sepay.vn/img?bank=<BANK_SHORT_NAME>&acc=<ACCOUNT_NUMBER>&template=compact&amount=<AMOUNT>&des=<ORDER_CODE>
```
- `des` truyền `order_code` chỉ gồm chữ và số (ví dụ `LH20261219001` cho đơn hàng, `NAP20261219001` cho nạp ví) để tránh ngân hàng cắt ký tự đặc biệt.

### 3.2. Cấu trúc Header & Payload Webhook SePay
- **Header xác thực:**
  ```http
  Authorization: Apikey <SEPAY_WEBHOOK_API_KEY>
  ```
- **JSON Payload mẫu:**
  ```json
  {
    "id": 92704,
    "gateway": "Vietcombank",
    "transactionDate": "2026-12-23 11:08:33",
    "accountNumber": "1017588888",
    "subAccount": "",
    "code": "LH20261219001",
    "content": "LH20261219001 chuyen tien",
    "transferType": "in",
    "description": "NGUYEN VAN A chuyen tien",
    "transferAmount": 500000,
    "accumulated": 105000000,
    "referenceCode": "FT24012345678"
  }
  ```
- **Xử lý an toàn phía backend:**
  1. Chỉ xử lý khi `transferType == "in"`.
  2. Kiểm tra `Authorization` header bằng so sánh hằng thời gian (`hmac.compare_digest`).
  3. Dùng `str(payload["id"])` làm `provider_transaction_id` (unique) để chống replay.
  4. Lưu toàn bộ JSON vào `Payment.raw_response` (không chứa secret header).
  5. Chạy trong `transaction.atomic()` + `select_for_update()`.
  6. Trả HTTP 200 `{"success": true}` trong < 30 giây.

### 3.3. Biến môi trường dự kiến (thêm vào `.env.example` sau khi chốt `DEC-001`)
```env
SEPAY_BANK_NAME=MBBank
SEPAY_ACCOUNT_NUMBER=0000000000
SEPAY_ACCOUNT_NAME=LEARNHUB DEMO
SEPAY_WEBHOOK_API_KEY=change-me-in-local-env
```
*(Tuyệt đối không commit giá trị thật vào Git.)*

---

## 4. Đề xuất phương án để nhóm chốt `DEC-001`

> **Nguyên tắc `AGENTS.md`:** AI/thành viên không tự ý chốt mâu thuẫn tài liệu; đề xuất dưới đây cần **Phát (nhóm trưởng)** và cả nhóm xác nhận rồi cập nhật vào `docs/04_quy_trinh_nhom/DECISIONS_CAN_CHOT.md`.

- **Đề xuất:**
  1. **Chọn SePay + VietQR làm cổng chính** để bám sát 100% SRS (`REQ-PAY-01`–`05`, `09`) và không phải viết lại tiêu chí nghiệm thu.
  2. **Dùng chế độ giả lập webhook (`REQ-PAY-04`, chỉ bật khi `DEBUG=True`)** làm công cụ phát triển và demo dự phòng khi không có mạng/ngân hàng; đồng thời thiết kế tầng `payments/providers/` dạng adapter để nếu nhóm muốn bổ sung **VNPay Sandbox** ở giai đoạn mở rộng thì không ảnh hưởng lõi `Order`/`Payment`/`Wallet`.
- **Câu hỏi cần nhóm chốt ở buổi họp cuối Tuần 1:**
  1. Nhóm có đồng ý chốt **SePay + VietQR + giả lập webhook `DEBUG=True`** cho `DEC-001` không?
  2. Khi demo Tuần 5 và Tuần 10, nhóm có cần test 1 giao dịch ngân hàng thật (2.000đ qua SePay) hay chỉ dùng SePay test webhook / giả lập `DEBUG=True`?
