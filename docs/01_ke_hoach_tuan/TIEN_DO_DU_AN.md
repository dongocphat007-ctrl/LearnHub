# Tiến độ dự án LearnHub

> **Cập nhật gần nhất:** Chủ nhật, `27/12/2026` (Cuối Tuần 1 — Sẵn sàng bước vào 3 tuần nước rút)  
> **Lộ trình hiện hành:** **Tuần 1 nền tảng (đã xong) + 3 tuần còn lại** (`Week 2`–`Week 4`, kết thúc **17/01/2027**, đóng băng tính năng **14/01/2027**) theo **`DEC-006`**. Các tuần thừa `Tuan_05`–`Tuan_10` và Milestones `Week 5`–`Week 10` đã được xóa sạch.  
> **Trạng thái kiểm thử trên `develop`:** `manage.py check` (0 lỗi), `makemigrations --check --dry-run` (sạch), **28/28 unit tests OK** (`accounts`: 3, `ui`: 6, `courses`: 10, `orders` & `payments`: 9).

---

## 1. Tổng quan tiến trình 4 mốc Milestones

| Mốc | Thời gian | Trạng thái | Tỉ trọng | Số Issues | Gate / Mục tiêu |
|---|---|---|---|---|---|
| **Week 1** | 21/12–27/12/2026 | **Hoàn tất kỹ thuật** *(chờ Approve PR `#32`)* | **25%** | 3 (`#11`, `#24`, `#26`) | 4 app nền + layout + 28/28 tests + 44 issues + 8 labels chuẩn. PR `#32` (`develop` → `main`) ở trạng thái `MERGEABLE`. |
| **Week 2** *(Tuần 1/3 còn lại)* | **28/12–03/01/2027** | **Bắt đầu `28/12`** | **25%** | 15 | Toàn bộ lõi **Must/P1** end-to-end & bàn giao 6 contract liên module. Demo E2E mua và học khóa `03/01`. |
| **Week 3** *(Tuần 2/3 còn lại)* | **04/01–10/01/2027** | Chưa bắt đầu | **30%** | 17 | Hoàn tất **100% P1** + cụm AI, Voucher/Ví (`refund_to_wallet`), Q&A, Dashboard giảng viên, Gamification & Chứng chỉ QR. |
| **Week 4** *(Tuần 3/3 còn lại)* | **11/01–17/01/2027** | Chưa bắt đầu | **20%** | 9 | `11–14/01`: Radar, Hoàn tiền, Hóa đơn/Doanh thu, `seed_demo` & P3 (**đóng băng `14/01`**). `15–17/01`: Regression, báo cáo & demo `v1.0`. |

---

## 2. Kết quả Tuần 1 & Đủ 12 phiếu nhiệm vụ cho 3 tuần còn lại

| Thành viên | Kết quả Tuần 1 (21/12–27/12) | Tuần 2 (`28/12–03/01`) | Tuần 3 (`04/01–10/01`) | Tuần 4 (`11/01–17/01`) |
|---|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | Repo, branch protection, `CODEOWNERS`, Docker PG16, `accounts` + giao diện đăng ký & `clean_email()` (3/3 tests), ERD User, README, `DEC-006` (PR `#1`, `#10`, `#23`, `#54`, `#55`, `#56`). | [Phiếu T2 Phát](./Tuan_02/Nhiem_vu_Tuan2_Phat.md)<br>(`#2`, `#4`, `#3`, `role_required`, `ask_ai`, `create_notification`) | [Phiếu T3 Phát](./Tuan_03/Nhiem_vu_Tuan3_Phat.md)<br>(`#5`, `#6`, `#7`, `#8`) | [Phiếu T4 Phát](./Tuan_04/Nhiem_vu_Tuan4_Phat.md)<br>(`#9`, `RADAR-07`, `seed_demo`, deploy & `v1.0`) |
| **Nguyễn Phan Minh Hiếu** (`@sidehieu03-collab`) | Project Board v2, ERD 10 bảng, `orders` + `payments` models/migrations/admin/`order_paid`/9 tests (verified PG16), khảo sát sandbox (`DEC-001`), review PR `#32` (PR `#22`). | [Phiếu T2 Hiếu](./Tuan_02/Nhiem_vu_Tuan2_Hieu.md)<br>(`#12`, `#13`, `#14`, FK `Course`, `order_paid`) | [Phiếu T3 Hiếu](./Tuan_03/Nhiem_vu_Tuan3_Hieu.md)<br>(`#15`, `#16`, `#17`, `#18`, `#19`, `refund_to_wallet`) | [Phiếu T4 Hiếu](./Tuan_04/Nhiem_vu_Tuan4_Hieu.md)<br>(`#20`, `#21`, báo cáo & regression) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | Milestones, ERD 8 bảng, `courses` models + migrations `0001` & `0002` (chống trùng `slug` + `uniq_topic_course_slug`), Admin, 10/10 tests (PR `#31`, `#41`). | [Phiếu T2 Nhi](./Tuan_02/Nhiem_vu_Tuan2_Nhi.md)<br>(`#27`, `#28`, `#29`, `#30`, `#33`, `get_published_courses`) | [Phiếu T3 Nhi](./Tuan_03/Nhiem_vu_Tuan3_Nhi.md)<br>(`#34`, `#35`, `#36`, `#37`) | [Phiếu T4 Nhi](./Tuan_04/Nhiem_vu_Tuan4_Nhi.md)<br>(`#38`, `#40`, `#39`, báo cáo & regression) |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | ERD `Enrollment`/`LessonProgress` đồng bộ với `courses`, `base.html`, `home`/`course_list`/`course_detail`, CSS & 6/6 tests `ui` (PR `#25`, `#53`). | [Phiếu T2 Trang](./Tuan_02/Nhiem_vu_Tuan2_Trang.md)<br>(`#43`, `#42`, `#44`, `#45`, `Enrollment`, `get_progress_percent`) | [Phiếu T3 Trang](./Tuan_03/Nhiem_vu_Tuan3_Trang.md)<br>(`#46`, `#47`, `#48`, `#49`, `get_topic_mastery`) | [Phiếu T4 Trang](./Tuan_04/Nhiem_vu_Tuan4_Trang.md)<br>(`#50`, `#51`, `#52`, hợp nhất báo cáo & demo) |

---

## 3. Việc cần làm ngay sáng 28/12/2026 (Mở màn Tuần 2)

1. **Hiếu (`@sidehieu03-collab`):** Bấm **`Approve`** trên [PR #32](https://github.com/dongocphat007-ctrl/LearnHub/pull/32) để Phát **Merge `develop` → `main`**, đóng `#11`, `#24`, `#26` và gắn tag `v0.1`.
2. **Phát + Hiếu:** Chốt chính thức **`DEC-001`** (SePay + VietQR + giả lập webhook `DEBUG=True`) và **`DEC-004`** (chọn Gemini/OpenAI cho `ask_ai()`).
3. **Bám 3 mốc mở khóa đầu Tuần 2:** **29/12** Phát bàn giao `role_required` → **30/12** Trang bàn giao `learning.Enrollment` → **31/12** Nhi bàn giao `get_published_courses()`.
4. **Đồng bộ môi trường:** Cả 4 thành viên `git pull origin develop`, chạy `docker compose up -d db`, `manage.py migrate` và `manage.py test accounts ui courses orders payments` trên PostgreSQL 16 trước khi mở nhánh Tuần 2.
