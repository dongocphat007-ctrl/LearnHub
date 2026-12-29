# Tuần 03 LearnHub (Tuần 2/3 còn lại — AI, Ưu đãi/Ví, Gamification & Chứng chỉ, Nhóm 4 người)

**Thời gian:** 04/01/2027–10/01/2027
**Mục tiêu:** Hoàn thiện **100% các REQ Must/P1 còn lại** (Chatbot AI, khung Chat UI, AI Quiz + Topic, Voucher/Đối soát) và triển khai toàn bộ cụm **tính năng nổi bật P2** của cả 4 thành viên (`DEC-008`, `DEC-010`).

## Demo cuối tuần (10/01/2027)

Chatbot tư vấn khóa thật & tra đơn của chính user; khung chat UI mượt ở mọi trang; AI sinh quiz/tóm tắt/flashcard; áp mã Voucher + đối soát giao dịch lệch + nạp/trả bằng Ví LearnHub; Q&A bài học; Video Note + XP/Huy hiệu/Streak/Leaderboard + Chứng chỉ PDF kèm mã QR xác thực.

## Bàn giao contract bắt buộc trong Tuần 3

| Hạn chốt | Contract | Người cung cấp | Người dùng |
|---|---|---|---|
| **06/01/2027** | API `POST /chatbot/ask/` hoạt động ổn định cho Chat UI | Phát | Giang Anh (`#46`) |
| **07/01/2027** | Hàm `orders/services/pricing_service.py::get_effective_price(course)` | Phát | Giang Anh (`ui`), Nhi (`courses`) |
| **08/01/2027** | Mức nhớ `Flashcard` theo `(user, topic)` | Nhi | Trang (`#50` Radar) |
| **09/01/2027** | Hàm `get_topic_mastery(user, course)` bản hoàn chỉnh | Trang | Phát (`RADAR-07`), Nhi (`#38`) |
| **10/01/2027** | Hàm `payments.services.wallet_service.refund_to_wallet(order)` | Phát | Trang (`#51`), Giang Anh (`#37` thu hồi thu nhập) |

## Danh sách 15 GitHub Issues của Tuần 3 (`Milestone: Week 3`)

| Owner | Issues | Mã REQ | Ưu tiên |
|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | • **Cụm Chatbot/Noti:** `#5` Chatbot tư vấn khóa & hỗ trợ đơn hàng; `#6` Lộ trình học cá nhân hóa AI; `#7` Thông báo trong app & email SMTP; `#8` Gia sư AI trong bài học<br>• **Cụm Orders/Payments** *(tiếp quản `DEC-010`)*: `#15` Voucher (atomic lock + hoàn lượt khi hết hạn) & học bổng `.edu.vn`; `#16` Đối soát giao dịch lệch (Order & WalletTopUp) & giả lập webhook `DEBUG=True`; `#17` Combo, Flash Sale & `get_effective_price(course)`; `#18` Ví LearnHub (nạp `NAP...`, trả ví & `refund_to_wallet`) | `REQ-AI-01`–`05`, `REQ-NOTI-01`–`02`, `REQ-ORDER-03`–`05`, `REQ-PAY-03`–`06` | P1 (`#5`, `#15`, `#16`) → P2 (`#6`–`#8`, `#17`, `#18`) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | `#34` AI sinh quiz, tóm tắt & gắn `Topic`; `#36` Flashcard AI lặp lại ngắt quãng & mức nhớ theo `Topic` | `REQ-AI-06`–`07`, `REQ-RADAR-01` | P1 (`#34`) → P2 (`#36`) |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | `#47` Ghi chú theo mốc thời gian video; `#49` Chứng chỉ PDF kèm mã QR `/certificates/verify/<mã>/` *(+ bàn giao `get_topic_mastery()` ngày 09/01)* | `REQ-LEARN-06`, `REQ-GAMI-04`, `REQ-RADAR-03` | P2 |
| **Giang Anh** *(thành viên bổ sung `DEC-008`)* | `#46` Khung giao diện Chatbot AI trên mọi trang; `#35` Hỏi đáp (Q&A) dưới bài học (`community`); `#48` Tạo app `gamification`: XP, cấp độ, huy hiệu, streak/heatmap & bảng xếp hạng tuần | `REQ-UI-04`, `REQ-COURSE-06`, `REQ-GAMI-01`–`03` | P1 (`#46`) → P2 (`#35`, `#48`) |

## Phiếu nhiệm vụ chi tiết theo thành viên (Tuần 3 — 4 phiếu)

- **Đỗ Ngọc Phát:** [Nhiem_vu_Tuan3_Phat.md](./Nhiem_vu_Tuan3_Phat.md) — `#5`–`#8` + tiếp quản & fix `#15`–`#18` (`/chatbot/ask/` **06/01**, `get_effective_price()` **07/01**, thông báo **08/01**, `refund_to_wallet()` **10/01**)
- **Nguyễn Thị Yến Nhi:** [Nhiem_vu_Tuan3_Nhi.md](./Nhiem_vu_Tuan3_Nhi.md) — `#34`, `#36` (AI Quiz + Topic **06/01**, Flashcard AI **08/01**)
- **Huỳnh Thị Kim Trang:** [Nhiem_vu_Tuan3_Trang.md](./Nhiem_vu_Tuan3_Trang.md) — `#47`, `#49` + `get_topic_mastery()` **09/01**
- **Giang Anh:** [Nhiem_vu_Tuan3_GiangAnh.md](./Nhiem_vu_Tuan3_GiangAnh.md) — `#46` Chat UI (**06/01**), `#35` Q&A (**07/01**), `#48` Gamification (**10/01**)

## Gate cuối tuần

- **100% tính năng Must/P1** phải được merge vào `develop` và chạy ổn định trước tối `10/01/2027`.
- Mọi tính năng AI đều đi qua `ask_ai()` có quota, cache, fallback và không lộ dữ liệu user khác; mọi luồng tiền/ví/voucher đều atomic + row lock + idempotent.
- Rà soát cuối ngày `10/01/2027` để chốt thứ tự hoàn thiện P2 cuối và P3 trong 4 ngày đầu Tuần 4.
