# Tuần 04 LearnHub (Tuần 3/3 còn lại — Chốt tính năng, Đóng băng 14/01, Báo cáo & Demo)

**Thời gian:** 11/01/2027–17/01/2027
**Mục tiêu:** Hoàn thiện toàn bộ phần P2 cuối (Radar kiến thức, Hoàn tiền thông minh, Hóa đơn PDF/Excel/Doanh thu), `seed_demo` và các mục P3 (chỉ sau khi P1/P2 ổn định); **đóng băng tính năng cuối ngày 14/01/2027**; dành trọn **15–17/01/2027** cho kiểm thử regression, sửa lỗi, hợp nhất báo cáo đồ án và tổng duyệt demo.

## Lịch chia 2 chặng trong Tuần 4

- **Chặng 1 (Thứ Hai 11/01 → Thứ Năm 14/01 — Hoàn thiện & Đóng băng tính năng):**
  - Hoàn tất toàn bộ P2 cuối (`#50`, `#38`, `#51`, `#20`), hoàn chỉnh `python manage.py seed_demo` (`REQ-OPS-02`, gồm dữ liệu quiz mạnh/yếu để Radar hiển thị đẹp) và triển khai P3 (`#9`, `#21`, `#39`, `#40`) sau khi P1/P2 đã xanh.
  - **23:59 Thứ Năm 14/01/2027:** **Đóng băng tính năng (Feature Freeze)** — mọi thành viên nộp phần báo cáo module theo `docs/02_quy_dinh_bao_cao/Cau_truc_bao_cao_do_an.md`.
- **Chặng 2 (Thứ Sáu 15/01 → Chủ nhật 17/01 — Regression, Báo cáo & Tổng duyệt Demo):**
  - Tuyệt đối **không thêm chức năng mới**; chỉ mở PR `fix/...` xử lý bug regression.
  - Trang (`#52`) chạy ma trận kiểm thử toàn hệ thống, test bộ câu hỏi mẫu chatbot, tổng hợp báo cáo 4 người, hoàn thiện slide, kịch bản demo và quay video dự phòng.
  - Phát merge bản ổn định từ `develop` vào `main`, gắn tag phát hành `v1.0`.

## Danh sách 9 GitHub Issues của Tuần 4 (`Milestone: Week 4`)

| Owner | Issues | Mã REQ | Ưu tiên |
|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | `#9` Gợi ý khóa liên quan & khóa học nổi bật *(kèm `REQ-RADAR-07` chatbot hỏi điểm yếu & hoàn thiện `seed_demo` `REQ-OPS-02`)* | `REQ-AI-08`, `REQ-RADAR-07`, `REQ-OPS-02` | P1 (`seed_demo`) → P3 (`#9`) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | `#38` Sinh quiz ôn tập đúng chủ đề yếu (`generate_review_quiz`); `#40` Bài tập chương + AI nhận xét sơ bộ; `#39` Lớp học live + `send_live_reminders` | `REQ-RADAR-06`, `REQ-COURSE-07`, `REQ-COURSE-08` | P2 (`#38`) → P3 (`#39`, `#40`) |
| **Nguyễn Phan Minh Hiếu** (`@sidehieu03-collab`) | `#20` Hóa đơn PDF, lịch sử giao dịch xuất Excel & biểu đồ doanh thu Chart.js; `#21` Tặng khóa học qua email (Gift Code) | `REQ-PAY-08`–`10`, `REQ-ORDER-07` | P2 (`#20`) → P3 (`#21`) |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | `#50` Radar kiến thức (`get_topic_mastery`, Chart.js, AI nhận xét + fallback); `#51` Kế hoạch học cá nhân & Hoàn tiền thông minh (`<7 ngày, <20%`, gọi `refund_to_wallet`); `#52` Kiểm thử toàn hệ thống, bộ câu hỏi mẫu chatbot, báo cáo & kịch bản demo | `REQ-RADAR-03`–`05`, `REQ-LEARN-07`, `REQ-PAY-07`, `REQ-UI-05` | P1 (`#52`) + P2 (`#50`, `#51`) |

## Phiếu nhiệm vụ chi tiết theo thành viên (Tuần 4)

- **Đỗ Ngọc Phát:** [Nhiem_vu_Tuan4_Phat.md](./Nhiem_vu_Tuan4_Phat.md) — `#9`, `REQ-RADAR-07`, `seed_demo` (**13/01**), báo cáo module (**14/01**), deploy & release `v1.0` (**15–17/01**)
- **Nguyễn Phan Minh Hiếu:** [Nhiem_vu_Tuan4_Hieu.md](./Nhiem_vu_Tuan4_Hieu.md) — `#20` (**12/01**), `#21` (**13–14/01**), báo cáo module (**14/01**), regression & demo (**15–17/01**)
- **Nguyễn Thị Yến Nhi:** [Nhiem_vu_Tuan4_Nhi.md](./Nhiem_vu_Tuan4_Nhi.md) — `#38` (**12/01**), `#40`, `#39` (**13–14/01**), báo cáo module (**14/01**), regression & demo (**15–17/01**)
- **Huỳnh Thị Kim Trang:** [Nhiem_vu_Tuan4_Trang.md](./Nhiem_vu_Tuan4_Trang.md) — `#50` (**12/01**), `#51` (**14/01**), `#52` ma trận test, bộ câu hỏi chatbot, hợp nhất báo cáo, slide & tổng duyệt demo (**15–17/01**)

## Gate bàn giao cuối cùng (17/01/2027)

- Nhánh `main` chạy sạch `manage.py check`, `migrate`, `seed_demo` (chạy lặp không tạo trùng) và toàn bộ test suite trên PostgreSQL 16.
- Không còn secret/debug/dữ liệu thật/file tạm trong repo.
- Có đầy đủ báo cáo đồ án hợp nhất, slide, ma trận test, kịch bản demo và video dự phòng.
