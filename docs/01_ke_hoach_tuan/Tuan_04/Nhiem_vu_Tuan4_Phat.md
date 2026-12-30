# Nhiệm vụ Tuần 4 — Đỗ Ngọc Phát (Nhóm trưởng)

**Thời gian:** `11/01/2027 – 17/01/2027` *(Tuần 3/3 còn lại — Đóng băng 14/01, Báo cáo 4 người & Demo `v1.0`)*  
**App phụ trách:** `orders`, `payments` *(tiếp quản theo `DEC-010`)*, `chatbot`, `ops`, báo cáo 2 cụm module & điều phối phát hành  
**Issues Tuần 4 (`Milestone: Week 4`):** [#20](https://github.com/dongocphat007-ctrl/LearnHub/issues/20), [#19](https://github.com/dongocphat007-ctrl/LearnHub/issues/19), [#9](https://github.com/dongocphat007-ctrl/LearnHub/issues/9), [#21](https://github.com/dongocphat007-ctrl/LearnHub/issues/21) *(+ `REQ-RADAR-07`, `REQ-OPS-02` `seed_demo`, `REQ-OPS-03`)*

## 1. Mốc cứng trong Tuần 4

| Mốc | Nội dung bắt buộc |
|---|---|
| **12/01** | Hoàn thiện `#20` (Hóa đơn PDF, Lịch sử giao dịch xuất Excel & Biểu đồ doanh thu Chart.js) + tích hợp `REQ-RADAR-07` vào Chatbot. |
| **13/01** | Hoàn thiện `#19` (Referral) + hợp nhất dữ liệu mẫu vào `python manage.py seed_demo` duy nhất (idempotent, đủ 3 vai trò `DEC-007`/`DEC-009`, khóa học, đơn/ví/đối soát & dữ liệu quiz mạnh/yếu cho Radar); hỗ trợ Trang test `#51` & Giang Anh test `#37`. |
| **23:59 Thứ Năm 14/01** | **ĐÓNG BĂNG TÍNH NĂNG (Feature Freeze):** hoàn thiện P3 (`#9`, `#21` sau khi P1/P2 xanh) & nộp đủ phần báo cáo của cả 2 cụm module (`accounts/chatbot/notifications/core/ops` và `orders/payments`) cho Giang Anh tổng hợp. |
| **15/01 – 17/01** | **Không thêm chức năng mới.** Fix bug regression, triển khai thử (`REQ-OPS-03`), quay video demo dự phòng, merge `develop` → `main` gắn tag `v1.0`. |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 11/01 — Thứ Ba 12/01 (`#20` & `REQ-RADAR-07` — P2 ưu tiên số 1):**
  - Kế thừa & sửa `#20` từ nhánh `PR #64` (`REQ-PAY-08`, `REQ-PAY-09`, `REQ-PAY-10`):
    1. Hóa đơn PDF: kiểm tra tràn trang phần tổng tiền cuối trang, cân nhắc nhúng font Unicode tiếng Việt, chỉ cho chủ đơn/Admin tải khi `order.status == paid` (user khác 403, chưa thanh toán 400).
    2. Lịch sử giao dịch & xuất Excel: thêm phân trang (`Paginator`), sanitize ký tự đầu `=`, `+`, `-`, `@` chống Excel Formula Injection.
    3. Biểu đồ doanh thu Chart.js: bổ sung bộ lọc `date_from`/`date_to` trên UI nối xuống fetch JSON + xử lý `.catch()`/loading state; dùng `@role_required("admin")` và chuẩn hóa UI theo `DEC-007`.
  - Tích hợp `get_topic_mastery()` (Trang bàn giao `09/01`) vào Chatbot (`REQ-RADAR-07`) để trả lời «mình đang yếu phần nào?» theo đúng `request.user` (chưa đủ dữ liệu thì báo rõ).
- **Thứ Tư 13/01 (`#19` Referral & Hợp nhất `seed_demo` `REQ-OPS-02`):**
  - Kế thừa & kiểm tra `#19` (`ReferralCode`, `Referral`, tách validator message riêng thay vì báo nhầm «Mã đơn hàng...», thưởng voucher đôi ở đơn `paid` đầu tiên, gọi `create_notification()`).
  - Gộp dữ liệu demo của `orders`/`payments` (gán đúng `role=User.Role.INSTRUCTOR` + `InstructorProfile`/`StudentProfile`) vào lệnh chuẩn `backend/core/management/commands/seed_demo.py` (không để 2 lệnh seed rời rạc).
  - Phối hợp Trang test tích hợp `refund_to_wallet(order)` (`#51`) và Giang Anh test thu hồi `InstructorEarning` (`#37`).
- **Thứ Năm 14/01 (P3 `#9`, `#21`, Đóng PR `#64` cũ & Nộp báo cáo module):**
  - Sau khi toàn bộ P1/P2 đã xanh: hoàn thiện `#9` (gợi ý khóa liên quan & khóa hot 30 ngày) và `#21` (`GiftCode` — sửa đủ các lỗi audit: hủy `GiftCode` khi đơn hết hạn/hủy/hoàn tiền, chặn `refund_to_wallet` nếu `GiftCode` đã `REDEEMED`, kiểm tra `recipient_email`, chỉ ghi `email_sent_at` khi gửi thành công, hiển thị `get_effective_price(course)` trên `gift_purchase.html`, không commit file kịch bản trùng hay file `.docx` nhị phân).
  - Đóng PR `#64` cũ; cập nhật lại báo cáo module `orders`/`payments` + báo cáo `accounts`/`chatbot`/`notifications`/`core`/`ops` đúng thực tế tích hợp và nộp cho Giang Anh trước **23:59 ngày 14/01**.
- **Thứ Sáu 15/01 — Chủ nhật 17/01 (`REQ-OPS-03`, Regression & Release `v1.0`):**
  - Xử lý bug regression theo ma trận test `#52` của Giang Anh & Trang; triển khai thử bản staging/demo (key qua `.env`, tắt `DEBUG`), tổng duyệt demo và gắn tag `v1.0` trên `main`.

## 3. Tiêu chí nghiệm thu (DoD)
- `seed_demo` chạy lặp 2 lần không trùng bản ghi; test đầy đủ PDF (nội dung + quyền 403/400), Excel (sanitize + lọc ngày), doanh thu thuần trừ hoàn tiền, GiftCode hủy khi hoàn tiền đơn, chatbot không đoán khi thiếu dữ liệu Radar.
