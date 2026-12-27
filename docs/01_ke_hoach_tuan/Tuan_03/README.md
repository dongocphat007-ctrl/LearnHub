# Tuần 03 LearnHub (Tuần 2/3 còn lại — AI, Ưu đãi/Ví, Gamification & Dashboard)

**Thời gian:** 04/01/2027–10/01/2027
**Mục tiêu:** Hoàn thiện **100% các REQ Must/P1 còn lại** (Chatbot AI, khung Chat UI, AI Quiz + Topic, Voucher/Đối soát) và triển khai toàn bộ cụm **tính năng nổi bật P2** của cả 4 phân hệ.

## Demo cuối tuần (10/01/2027)

Chatbot tư vấn khóa thật & tra đơn của chính user; khung chat UI mượt ở mọi trang; AI sinh quiz/tóm tắt/flashcard; áp mã Voucher + đối soát giao dịch lệch + nạp/trả bằng Ví LearnHub; Q&A bài học + Dashboard/Payout giảng viên; Video Note + XP/Huy hiệu/Streak/Leaderboard + Chứng chỉ PDF kèm mã QR xác thực.

## Bàn giao contract bắt buộc trong Tuần 3

| Hạn chốt | Contract | Người cung cấp | Người dùng |
|---|---|---|---|
| **06/01/2027** | API `/chatbot/ask/` hoạt động ổn định cho Chat UI | Phát | Trang (`#46`) |
| **09/01/2027** | Hàm `get_topic_mastery(user, course)` bản hoàn chỉnh | Trang | Phát (`RADAR-07`), Nhi (`#38`) |
| **10/01/2027** | Hàm `payments.services.refund_to_wallet(order)` | Hiếu | Trang (`#51` đầu Tuần 4) |

## Danh sách 17 GitHub Issues của Tuần 3 (`Milestone: Week 3`)

| Owner | Issues | Mã REQ | Ưu tiên |
|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | `#5` Chatbot tư vấn khóa & hỗ trợ đơn hàng; `#6` Lộ trình học cá nhân hóa AI; `#7` Thông báo trong app & email (`create_notification`); `#8` Gia sư AI trong bài học | `REQ-AI-01`–`05`, `REQ-NOTI-01`–`02` | P1 (`#5`) → P2 (`#6`–`#8`) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | `#34` AI sinh quiz, tóm tắt & gắn `Topic`; `#35` Hỏi đáp (Q&A) dưới bài học; `#36` Flashcard AI lặp lại ngắt quãng; `#37` Dashboard giảng viên, thu nhập 70% (`order_paid`) & rút tiền `PayoutRequest` | `REQ-AI-06`–`07`, `REQ-RADAR-01`, `REQ-COURSE-06`, `REQ-INSTR-01`–`03` | P1 (`#34`) → P2 (`#35`–`#37`) |
| **Nguyễn Phan Minh Hiếu** (`@sidehieu03-collab`) | `#15` Voucher (atomic lock) & học bổng `.edu.vn`; `#16` Đối soát giao dịch lệch & giả lập webhook `DEBUG=True`; `#17` Combo, Flash Sale & `get_effective_price(course)`; `#18` Ví LearnHub (nạp `NAP...`, trả ví & `refund_to_wallet`); `#19` Giới thiệu bạn bè (Referral) | `REQ-ORDER-03`–`06`, `REQ-PAY-03`–`06` | P1 (`#15`, `#16`) → P2 (`#17`–`#19`) |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | `#46` Khung giao diện Chatbot AI trên mọi trang; `#47` Ghi chú theo mốc thời gian video; `#48` XP, cấp độ, huy hiệu, streak/heatmap & bảng xếp hạng tuần; `#49` Chứng chỉ PDF kèm mã QR `/certificates/verify/<mã>/` | `REQ-UI-04`, `REQ-LEARN-06`, `REQ-GAMI-01`–`04` | P1 (`#46`) → P2 (`#47`–`#49`) |

## Phiếu nhiệm vụ chi tiết theo thành viên (Tuần 3)

- **Đỗ Ngọc Phát:** [Nhiem_vu_Tuan3_Phat.md](./Nhiem_vu_Tuan3_Phat.md) — `#5`, `#6`, `#7`, `#8` (bàn giao `/chatbot/ask/` **06/01**, hệ thống thông báo **08/01**)
- **Nguyễn Phan Minh Hiếu:** [Nhiem_vu_Tuan3_Hieu.md](./Nhiem_vu_Tuan3_Hieu.md) — `#15`, `#16`, `#17`, `#18`, `#19` (bàn giao `get_effective_price()` **07/01**, `refund_to_wallet()` **10/01**)
- **Nguyễn Thị Yến Nhi:** [Nhiem_vu_Tuan3_Nhi.md](./Nhiem_vu_Tuan3_Nhi.md) — `#34`, `#35`, `#36`, `#37` (AI Quiz + Topic **06/01**, Flashcard **08/01**, Dashboard/Payout **10/01**)
- **Huỳnh Thị Kim Trang:** [Nhiem_vu_Tuan3_Trang.md](./Nhiem_vu_Tuan3_Trang.md) — `#46`, `#47`, `#48`, `#49` (Chat UI **06/01**, `get_topic_mastery()` **09/01**, Gamification & Chứng chỉ QR **10/01**)

## Gate cuối tuần

- **100% tính năng Must/P1** phải được merge vào `develop` và chạy ổn định trước tối `10/01/2027`.
- Mọi tính năng AI đều đi qua `ask_ai()` có quota, cache, fallback và không lộ dữ liệu user khác; mọi luồng tiền/ví/voucher/payout đều atomic + row lock + idempotent.
- Rà soát cuối ngày `10/01/2027` để quyết định thứ tự hoàn thiện các việc P2 cuối và P3 trong 4 ngày đầu Tuần 4.
