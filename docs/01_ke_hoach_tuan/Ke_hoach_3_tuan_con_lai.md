# Kế hoạch LearnHub — Lộ trình rút gọn 3 tuần còn lại (`DEC-006`)

> **Quyết định (`27/12/2026` — `DEC-006`):** Sau khi hoàn tất **Tuần 1 nền tảng (`21/12–27/12/2026`)**, nhóm trưởng Đỗ Ngọc Phát rút gọn tiến trình còn đúng **3 tuần nước rút (`Week 2`–`Week 4`, kết thúc `17/01/2027`)**, xóa toàn bộ các tuần cũ thừa (`Tuan_05`–`Tuan_10` / Milestones `Week 5`–`Week 10`), giữ nguyên đủ **44 GitHub Issues** và **71 mã REQ**, thực hiện nghiêm ngặt thứ tự ưu tiên **P1 → P2 → P3**.

---

## 1. Lộ trình tổng thể (Tuần 1 đã xong + 3 tuần còn lại)

| Tuần | Thời gian | Vai trò | Mục tiêu & Demo / Gate cuối tuần | Số Issue |
|---|---|---|---|---|
| **T1** (`Week 1`) | 21/12–27/12/2026 | Nền tảng *(đã xong)* | Repo, Docker PG16, layout `base.html`, ERD 4 phân hệ, 4 app nền + **28/28 tests pass**, đủ 44 issues & labels. | 3 (`#11`, `#24`, `#26`) |
| **T2** (`Week 2`) | **28/12/2026–03/01/2027** | **Tuần 1/3 còn lại** — Lõi P1 & Contract | Hoàn thiện toàn bộ lõi E2E P1 & bàn giao 6 contract liên module. **Demo `03/01`:** Đăng ký/login → tạo & duyệt khóa → tìm `SearchVector` → thanh toán QR/Webhook cấp `Enrollment` → học bài, làm quiz & đánh giá. | 15 (`#2`–`#4`, `#12`–`#14`, `#27`–`#30`, `#33`, `#42`–`#45`) |
| **T3** (`Week 3`) | **04/01/2027–10/01/2027** | **Tuần 2/3 còn lại** — AI, Ví, Gamification & Dashboard | Hoàn thiện **100% P1** còn lại + toàn bộ cụm P2 trọng tâm; bàn giao `/chatbot/ask/`, `get_topic_mastery()`, `refund_to_wallet()`. **Demo `10/01`:** Chatbot/Quiz/Flashcard AI, Voucher/Ví, Q&A, Dashboard giảng viên, Gamification & Chứng chỉ QR. | 17 (`#5`–`#8`, `#15`–`#19`, `#34`–`#37`, `#46`–`#49`) |
| **T4** (`Week 4`) | **11/01/2027–17/01/2027** | **Tuần 3/3 còn lại** — Chốt, Đóng băng 14/01 & Demo `v1.0` | **11–14/01:** Radar kiến thức, Hoàn tiền thông minh, Hóa đơn/Excel/Doanh thu, `seed_demo` & P3 (**đóng băng tính năng 23:59 ngày `14/01`**, nộp báo cáo module). **15–17/01:** Chỉ regression, sửa lỗi, hợp nhất báo cáo, slide & tổng duyệt demo `v1.0`. | 9 (`#9`, `#20`–`#21`, `#38`–`#40`, `#50`–`#52`) |

---

## 2. Lịch nhiệm vụ chi tiết theo từng người × 3 tuần còn lại

| Thành viên | Tuần 2 (`28/12–03/01`) — Tuần 1/3 | Tuần 3 (`04/01–10/01`) — Tuần 2/3 | Tuần 4 (`11/01–17/01`) — Tuần 3/3 |
|---|---|---|---|
| **Đỗ Ngọc Phát**<br>*(`@dongocphat007-ctrl`)* | **[Phiếu T2](./Tuan_02/Nhiem_vu_Tuan2_Phat.md)**<br>• `#2` Auth core + `role_required` (**29/12**)<br>• `#4` Profile & Admin user<br>• `#3` Google OAuth<br>• Bàn giao `ask_ai()` (**01/01**), `create_notification()` & khung `seed_demo` (**03/01**) | **[Phiếu T3](./Tuan_03/Nhiem_vu_Tuan3_Phat.md)**<br>• `#5` Chatbot tư vấn & tra đơn (**bàn giao `/chatbot/ask/` 06/01**)<br>• `#7` Thông báo chuông + email SMTP<br>• `#6` Lộ trình học AI<br>• `#8` Gia sư AI trong bài học | **[Phiếu T4](./Tuan_04/Nhiem_vu_Tuan4_Phat.md)**<br>• `REQ-RADAR-07` chatbot điểm yếu & `#9` Gợi ý khóa/khóa hot<br>• Hoàn thiện `seed_demo` (**13/01**)<br>• Nộp báo cáo module (**14/01**)<br>• Deploy thử, regression & release `v1.0` (**15–17/01**) |
| **Nguyễn Phan Minh Hiếu**<br>*(`@sidehieu03-collab`)* | **[Phiếu T2](./Tuan_02/Nhiem_vu_Tuan2_Hieu.md)**<br>• `#12` Giỏ hàng + FK `courses.Course` (**30/12**)<br>• `#13` Đặt hàng, snapshot giá, mã `LH...`, hết hạn 30p<br>• `#14` VietQR & Webhook SePay + **bàn giao `order_paid` (03/01)** | **[Phiếu T3](./Tuan_03/Nhiem_vu_Tuan3_Hieu.md)**<br>• `#15` Voucher atomic lock & học bổng `.edu.vn`<br>• `#16` Đối soát lệch & giả lập webhook `DEBUG=True`<br>• `#17` Combo, Flash Sale & `get_effective_price()` (**07/01**)<br>• `#18` Ví LearnHub + **bàn giao `refund_to_wallet()` (10/01)**<br>• `#19` Giới thiệu bạn bè (Referral) | **[Phiếu T4](./Tuan_04/Nhiem_vu_Tuan4_Hieu.md)**<br>• `#20` Hóa đơn PDF, lịch sử Excel & biểu đồ doanh thu (**12/01**)<br>• Hỗ trợ Trang test hoàn tiền `#51` & `#21` Gift Code P3 (**13–14/01**)<br>• Nộp báo cáo module (**14/01**)<br>• Regression luồng tiền & tổng duyệt demo (**15–17/01**) |
| **Nguyễn Thị Yến Nhi**<br>*(`@nhi150807-blip`)* | **[Phiếu T2](./Tuan_02/Nhiem_vu_Tuan2_Nhi.md)**<br>• `#27` CRUD khóa học<br>• `#28` Chương/bài/thứ tự/tài liệu + **bàn giao `get_published_courses()` (31/12)**<br>• `#29` Gửi duyệt khóa & `#30` Admin duyệt/từ chối<br>• `#33` Học thử `is_preview` & chặn bài chưa mua | **[Phiếu T3](./Tuan_03/Nhiem_vu_Tuan3_Nhi.md)**<br>• `#34` AI sinh quiz, tóm tắt & gắn `Topic` (**06/01**)<br>• `#35` Hỏi đáp (Q&A) bài học<br>• `#36` Flashcard AI lặp lại ngắt quãng (**08/01**)<br>• `#37` Dashboard giảng viên, 70% `InstructorEarning` & `PayoutRequest` (**10/01**) | **[Phiếu T4](./Tuan_04/Nhiem_vu_Tuan4_Nhi.md)**<br>• `#38` `generate_review_quiz(user, topic)` (**12/01**)<br>• `#40` Bài tập + AI nhận xét sơ bộ & `#39` Lớp live `send_live_reminders` (**13–14/01**, P3 sau P1/P2)<br>• Nộp báo cáo module (**14/01**)<br>• Regression `courses` & tổng duyệt demo (**15–17/01**) |
| **Huỳnh Thị Kim Trang**<br>*(`@tranghuynhitwork-prog`)* | **[Phiếu T2](./Tuan_02/Nhiem_vu_Tuan2_Trang.md)**<br>• `#43` Tạo `learning` + **bàn giao `Enrollment`/`QuizAttempt` (30/12)**, trang học bài & **`get_progress_percent()` (03/01)**<br>• `#42` Nối `courses.Course` + `SearchVector` (**31/12**)<br>• `#44` Làm quiz tự động chấm<br>• `#45` Đánh giá sao, bình luận & Wishlist | **[Phiếu T3](./Tuan_03/Nhiem_vu_Tuan3_Trang.md)**<br>• `#46` Khung Chat AI trên mọi trang (**06/01**)<br>• `#47` Ghi chú theo mốc video<br>• `#48` XP, cấp độ, huy hiệu, streak/heatmap & leaderboard tuần (**08/01**)<br>• **Bàn giao `get_topic_mastery()` (09/01)** & `#49` Chứng chỉ PDF + mã QR (**10/01**) | **[Phiếu T4](./Tuan_04/Nhiem_vu_Tuan4_Trang.md)**<br>• `#50` Biểu đồ Radar Chart.js + AI nhận xét có fallback (**12/01**)<br>• `#51` Kế hoạch học cá nhân & Hoàn tiền `<7 ngày, <20%` (**14/01**)<br>• `#52` Chạy ma trận test, bộ câu hỏi chatbot, **hợp nhất báo cáo, slide & tổng duyệt demo (15–17/01)** |

---

## 3. Quy tắc kỷ luật & Quy ước nghiệp vụ (`DEC-006`, `DEC-007`)

1. **Quy ước giao diện (`DEC-007`):** Chỉ lấy **khung layout và design tokens** từ dự án Quản lý văn bản (`src/styles/global.css`, `tailwind.config.js`) cho **từng trang riêng của LearnHub** — **KHÔNG** bê bất kỳ nghiệp vụ/widget/menu quản lý văn bản nào vào LearnHub.
2. **Quy ước người dùng (`DEC-007`, không làm lộn):**
   - **Học viên (`student`)** = nhân viên trong công ty (có **Phòng ban**, **Chức vụ**, mã nhân viên).
   - **Giảng viên (`instructor`)** = giảng viên **thỉnh giảng** công ty mời từ bên ngoài về (có **Bằng cấp**, **Trình độ**, **Chứng chỉ**, chuyên môn, kinh nghiệm, đơn vị công tác gốc, tiểu sử — xem [erd-user.md](../learnhub/architecture/erd-user.md)).
3. **Ưu tiên bắt buộc:** **P1 → P2 → P3** (`#9`, `#21`, `#39`, `#40` là P3 — chỉ triển khai khi toàn bộ P1 và P2 cùng nhánh đã xanh test).
4. **Đóng băng tính năng cuối ngày `14/01/2027`:** Từ `15/01` đến `17/01/2027` chỉ sửa lỗi regression, hoàn thiện báo cáo đồ án và tổng duyệt demo.
5. **Tra cứu chi tiết từng tuần:** [Tuan_01/README.md](./Tuan_01/README.md) · [Tuan_02/README.md](./Tuan_02/README.md) · [Tuan_03/README.md](./Tuan_03/README.md) · [Tuan_04/README.md](./Tuan_04/README.md) · [TIEN_DO_DU_AN.md](./TIEN_DO_DU_AN.md).
