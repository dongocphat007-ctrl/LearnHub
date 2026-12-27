# Tiến độ dự án LearnHub

> **Cập nhật gần nhất:** Chủ nhật, `27/12/2026` (Cuối Tuần 1 — Chuyển tiếp sang Tuần 2)  
> **Lộ trình hiện hành:** Rút gọn còn **3 tuần còn lại** (`Week 2`–`Week 4`, kết thúc **17/01/2027**, đóng băng tính năng **14/01/2027**) theo **`DEC-006`**.  
> **Trạng thái kiểm thử trên `develop`:** `manage.py check` (0 lỗi), `makemigrations --check --dry-run` (sạch), **28/28 unit tests OK** (`accounts`: 3, `ui`: 6, `courses`: 10, `orders` & `payments`: 9).

---

## 1. Tổng quan theo tuần (4 mốc Milestones mở trên GitHub)

| Mốc | Thời gian | Trạng thái | Tỉ trọng tiến độ | Số Issues | Ghi chú / Gate |
|---|---|---|---|---|---|
| **Week 1** | 21/12–27/12/2026 | **Hoàn tất kỹ thuật (chờ Approve PR `#32`)** | **25% (1/4 mốc)** | 3 (`#11`, `#24`, `#26`) | Đủ 4 app nền + layout + 28/28 tests + 44 issues + 8 labels chuẩn. PR `#32` (`develop` → `main`) ở trạng thái `MERGEABLE`, chờ `@sidehieu03-collab` bấm `Approve`. |
| **Week 2** *(Tuần 1/3 còn lại)* | **28/12–03/01/2027** | **Sắp bắt đầu (ngày mai)** | **25%** | 15 (`#2`–`#4`, `#12`–`#14`, `#27`–`#30`, `#33`, `#42`–`#45`) | Toàn bộ lõi **Must/P1** end-to-end & bàn giao 6 contract liên module. Demo E2E mua và học khóa ngày `03/01`. |
| **Week 3** *(Tuần 2/3 còn lại)* | **04/01–10/01/2027** | Chưa bắt đầu | **30%** | 17 (`#5`–`#8`, `#15`–`#19`, `#34`–`#37`, `#46`–`#49`) | Hoàn tất **100% P1** + cụm AI, Voucher/Ví (`refund_to_wallet`), Q&A, Dashboard giảng viên, Gamification & Chứng chỉ QR. |
| **Week 4** *(Tuần 3/3 còn lại)* | **11/01–17/01/2027** | Chưa bắt đầu | **20%** | 9 (`#9`, `#20`–`#21`, `#38`–`#40`, `#50`–`#52`) | `11–14/01`: Radar, Hoàn tiền, Hóa đơn/Doanh thu, `seed_demo` & P3 (**đóng băng 14/01**). `15–17/01`: Regression, báo cáo & demo `v1.0`. |

---

## 2. Kết quả Tuần 1 theo từng thành viên (21/12–27/12/2026)

| Thành viên | Kết quả Tuần 1 | PR đã gộp | Issues đang phụ trách (tổng 44) | Phiếu nhiệm vụ Tuần 2 |
|---|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | Hoàn tất repo, branch protection, `CODEOWNERS`, Docker PG16, `accounts` + giao diện đăng ký & `clean_email()` (3/3 tests), ERD User, README, rút lịch `DEC-006`. | `#1`, `#10`, `#23`, `#54`, `#55` | 8 (`#2`–`#9`) | [Nhiem_vu_Tuan2_Phat.md](./Tuan_02/Nhiem_vu_Tuan2_Phat.md) |
| **Nguyễn Phan Minh Hiếu** (`@sidehieu03-collab`) | Hoàn tất Project Board v2, ERD 10 bảng, `orders` + `payments` models/migrations/admin/`order_paid`/9 tests (verified PG16), khảo sát sandbox (`DEC-001`), review PR `#32`. | `#22` | 11 (`#11`–`#21`) | [Nhiem_vu_Tuan2_Hieu.md](./Tuan_02/Nhiem_vu_Tuan2_Hieu.md) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | Hoàn tất Milestones, ERD 8 bảng, `courses` models + migrations `0001` & `0002` (chống trùng `slug` + `uniq_topic_course_slug`), Admin, 10/10 tests. | `#31`, `#41` | 13 (`#26`–`#30`, `#33`–`#40`) | [Nhiem_vu_Tuan2_Nhi.md](./Tuan_02/Nhiem_vu_Tuan2_Nhi.md) |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | Hoàn tất ERD `Enrollment`/`LessonProgress` (đồng bộ tên trường với `courses`), `base.html`, 3 trang `home`/`course_list`/`course_detail`, CSS & 6/6 unit tests `ui`. | `#25`, `#53` | 12 (`#24`, `#42`–`#52`) | [Nhiem_vu_Tuan2_Trang.md](./Tuan_02/Nhiem_vu_Tuan2_Trang.md) |

---

## 3. Việc cần chốt ngay đầu ngày 28/12/2026 (Mở màn Tuần 2)

1. **Hiếu (`@sidehieu03-collab`):** Bấm **`Approve`** trên [PR #32](https://github.com/dongocphat007-ctrl/LearnHub/pull/32) để Phát bấm **Merge `develop` → `main`**, đóng 3 issue Tuần 1 (`#11`, `#24`, `#26`) và gắn tag `v0.1`.
2. **Phát + Hiếu:** Chốt chính thức **`DEC-001`** (SePay + VietQR + giả lập webhook `DEBUG=True`) trong `docs/04_quy_trinh_nhom/DECISIONS_CAN_CHOT.md` để Hiếu mở khóa `#14` ngay trong Tuần 2.
3. **Phát + Cả nhóm:** Chốt **29/12** bàn giao `role_required` (Phát), **30/12** bàn giao `learning.Enrollment` (Trang), **31/12** bàn giao `get_published_courses()` (Nhi) — đây là 3 điểm nghẽn quyết định toàn bộ Tuần 2 và Tuần 3.
4. **Cả nhóm chạy lại trên PostgreSQL 16:** Sau khi kéo `develop` mới nhất (`git pull origin develop`), chạy `docker compose up -d db`, `manage.py migrate` và `manage.py test accounts ui courses orders payments` trên máy từng người để đảm bảo đồng nhất môi trường trước khi tạo nhánh Tuần 2.
