# Tiến độ dự án LearnHub

> **Cập nhật gần nhất:** Thứ Ba, `29/12/2026` (Tuần 2 — Chốt `DEC-008` bổ sung **Giang Anh**, `DEC-009`, `DEC-001`, và `DEC-010` **Đỗ Ngọc Phát** tiếp quản toàn bộ `orders`/`payments` sau khi Nguyễn Phan Minh Hiếu rút khỏi nhóm)  
> **Đội hình hiện hành (4 thành viên):** **Đỗ Ngọc Phát** (Nhóm trưởng), **Nguyễn Thị Yến Nhi**, **Huỳnh Thị Kim Trang**, **Giang Anh**.  
> **Lộ trình hiện hành:** **Tuần 1 nền tảng (đã hoàn tất `v0.1`) + 3 tuần nước rút** (`Week 2`–`Week 4`, kết thúc **17/01/2027**, đóng băng tính năng **14/01/2027**).  
> **Trạng thái kiểm thử hiện tại:** Trên `main`/`develop`: 28/28 tests pass; trên nhánh Tuần 2 của Phát (`feature/accounts-auth-profile-admin`): đã hoàn tất sớm cụm `accounts`/`core`/`notifications`/`ui shell` (`DEC-007`, `DEC-009`) và đang chuyển sang tiếp nhận/fix nhánh `orders`/`payments` Tuần 2.

---

## 1. Tổng quan tiến trình 4 mốc Milestones

| Mốc | Thời gian | Trạng thái | Tỉ trọng | Số Issues | Gate / Mục tiêu |
|---|---|---|---|---|---|
| **Week 1** | 21/12–27/12/2026 | **Đã hoàn tất & merge `main` (`v0.1`)** | **25%** | 3 (`#11`, `#24`, `#26` — đã đóng) | 4 app nền + layout + 28/28 tests + 44 issues + 8 labels chuẩn. PR `#32` đã merge vào `main`. |
| **Week 2** *(Tuần 1/3 còn lại)* | **28/12–03/01/2027** | **Đang triển khai** *(Phát đã xong cụm Auth/Core/Noti, đang tiếp nhận `#12`–`#14`)* | **25%** | 15 | Toàn bộ lõi **Must/P1** end-to-end & bàn giao 6 contract liên module. Demo E2E mua và học khóa `03/01`. |
| **Week 3** *(Tuần 2/3 còn lại)* | **04/01–10/01/2027** | Chưa bắt đầu | **30%** | 15 | Hoàn tất **100% P1** + cụm AI, Voucher/Ví (`get_effective_price`, `refund_to_wallet`), Q&A, Video Note, Gamification & Chứng chỉ QR. |
| **Week 4** *(Tuần 3/3 còn lại)* | **11/01–17/01/2027** | Chưa bắt đầu | **20%** | 11 | `11–14/01`: Dashboard GV 70%/Payout, Radar, Hoàn tiền, Hóa đơn/Doanh thu, Referral, `seed_demo` & P3 (**đóng băng `14/01`**). `15–17/01`: Regression, báo cáo 4 người & demo `v1.0`. |

---

## 2. Kết quả Tuần 1 & Đủ 12 phiếu nhiệm vụ cho 4 thành viên hiện hành × 3 tuần còn lại

| Thành viên | Kết quả Tuần 1 (21/12–27/12 — Đã hoàn tất) | Tuần 2 (`28/12–03/01`) | Tuần 3 (`04/01–10/01`) | Tuần 4 (`11/01–17/01`) |
|---|---|---|---|---|
| **1. Đỗ Ngọc Phát** (`@dongocphat007-ctrl` — Nhóm trưởng) | Repo, branch protection, `CODEOWNERS`, Docker PG16, `accounts` + ERD User, README, `DEC-006`, `DEC-007`, merge `v0.1` (PR `#1`, `#10`, `#23`, `#32`, `#54`–`#59`). *(+ Tiếp quản nền tảng `orders`/`payments` Tuần 1 PR `#22` từ Hiếu theo `DEC-010`)* | [Phiếu T2 Phát](./Tuan_02/Nhiem_vu_Tuan2_Phat.md)<br>• `#2`, `#4`, `#3`, `role_required`, `ask_ai`, `create_notification`, `seed_demo` *(đã xong local)*<br>• Tiếp quản & fix `#12`, `#13`, `#14` (`order_paid`) | [Phiếu T3 Phát](./Tuan_03/Nhiem_vu_Tuan3_Phat.md)<br>• `#5`, `#6`, `#7`, `#8` (`/chatbot/ask/`, thông báo)<br>• Tiếp quản & fix `#15`, `#16`, `#17`, `#18` (`get_effective_price`, `refund_to_wallet`) | [Phiếu T4 Phát](./Tuan_04/Nhiem_vu_Tuan4_Phat.md)<br>• Tiếp quản & fix `#20`, `#19`, `#21`<br>• `#9`, `RADAR-07`, gộp `seed_demo`, báo cáo 2 cụm, deploy & `v1.0` |
| **2. Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | Milestones, ERD 8 bảng, `courses` models + migrations `0001` & `0002`, Admin, 10/10 tests (PR `#31`, `#41`). | [Phiếu T2 Nhi](./Tuan_02/Nhiem_vu_Tuan2_Nhi.md)<br>(`#27`–`#30`, `#33`, `get_published_courses`) | [Phiếu T3 Nhi](./Tuan_03/Nhiem_vu_Tuan3_Nhi.md)<br>(`#34` AI Quiz/Topic, `#36` Flashcard AI) | [Phiếu T4 Nhi](./Tuan_04/Nhiem_vu_Tuan4_Nhi.md)<br>(`#38` Review Quiz, `#40`, `#39`, báo cáo & regression) |
| **3. Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | ERD `Enrollment`/`LessonProgress` đồng bộ với `courses`, `base.html`, `home`/`course_list`/`course_detail`, CSS & 6/6 tests `ui` (PR `#25`, `#53`). | [Phiếu T2 Trang](./Tuan_02/Nhiem_vu_Tuan2_Trang.md)<br>(`#43`, `#44`, `Enrollment`/`QuizAttempt`, `get_progress_percent`) | [Phiếu T3 Trang](./Tuan_03/Nhiem_vu_Tuan3_Trang.md)<br>(`#47` VideoNote, `#49` Chứng chỉ QR, `get_topic_mastery`) | [Phiếu T4 Trang](./Tuan_04/Nhiem_vu_Tuan4_Trang.md)<br>(`#50` Radar, `#51` Hoàn tiền, báo cáo & phối hợp `#52`) |
| **4. Giang Anh** *(bổ sung từ 28/12 — `DEC-008`)* | *(Tham gia từ đầu Tuần 2 — onboarding `28–29/12`)* | [Phiếu T2 Giang Anh](./Tuan_02/Nhiem_vu_Tuan2_GiangAnh.md)<br>(Onboarding + `#42` UI/`SearchVector` + `#45` app `community`: Review/Wishlist) | [Phiếu T3 Giang Anh](./Tuan_03/Nhiem_vu_Tuan3_GiangAnh.md)<br>(`#46` Chat UI, `#35` Q&A, `#48` app `gamification`) | [Phiếu T4 Giang Anh](./Tuan_04/Nhiem_vu_Tuan4_GiangAnh.md)<br>(`#37` app `lecturer` 70%/Payout, `#52` chủ trì QA, hợp nhất báo cáo 4 người & demo) |

> *Ghi chú lịch sử:* Thành viên cũ Nguyễn Phan Minh Hiếu (`@sidehieu03-collab`) đã hoàn thành nhiệm vụ Tuần 1 (`#11`, PR `#22`) và rút khỏi nhóm từ ngày `29/12/2026` theo `DEC-010`.

---

## 3. Việc cần làm ngay từ 29/12/2026 (Tuần 2 sau khi chốt `DEC-010`)

1. **Phát:**
   - Khai báo biến cấu hình `SEPAY_*` và `EDU_SCHOLARSHIP_*` vào `backend/config/settings.py` & `.env.example` theo `DEC-001`.
   - Push và merge nhánh `feature/accounts-auth-profile-admin` (gồm cả bộ tài liệu `DEC-008`, `DEC-009`, `DEC-010`) vào `develop` để mở khóa `role_required`, `accounts:login`, `base.html` mới, `ask_ai()`, `create_notification()` cho cả nhóm.
   - Gán lại Issues `#12`–`#21` về `@dongocphat007-ctrl`, thêm tài khoản GitHub của **Giang Anh** vào repo & gán 7 issues (`#42`, `#45`, `#46`, `#35`, `#48`, `#37`, `#52`).
   - Tạo nhánh mới từ `develop` kế thừa code của PR `#62`, sửa 6 lỗi đã audit (Open Redirect, race condition, regex `LH...`, reactivate `Enrollment`, đơn 0đ, UI Dark Mode/responsive) → mời **Trang/Nhi** review & merge hoàn tất `#12`–`#14`, sau đó đóng các PR cũ `#62`–`#64`.
2. **Trang & Nhi:** Bàn giao đúng mốc **30/12** (`learning.Enrollment`/`QuizAttempt` — Trang) và **31/12** (`get_published_courses()` — Nhi).
3. **Giang Anh:** Đồng bộ `develop` mới nhất (đã có `base.html` Dark Mode & `DEC-009` badge) để triển khai `#42` (`SearchVector`, nối `courses.Course` thật) và `#45` (app `community`).
