# Tuần 04 LearnHub (Tuần 3/3 còn lại — Chốt tính năng, Đóng băng 14/01, Báo cáo 4 người & Demo)

**Thời gian:** 11/01/2027–17/01/2027
**Mục tiêu:** Hoàn thiện toàn bộ phần P2 cuối (Dashboard giảng viên 70%/Payout, Radar kiến thức, Hoàn tiền thông minh, Hóa đơn PDF/Excel/Doanh thu, Referral), `seed_demo` và các mục P3 (chỉ sau khi P1/P2 ổn định); **đóng băng tính năng cuối ngày 14/01/2027**; dành trọn **15–17/01/2027** cho kiểm thử regression, sửa lỗi, hợp nhất báo cáo đồ án 4 thành viên và tổng duyệt demo `v1.0`.

## Lịch chia 2 chặng trong Tuần 4

- **Chặng 1 (Thứ Hai 11/01 → Thứ Năm 14/01 — Hoàn thiện & Đóng băng tính năng):**
  - Hoàn tất toàn bộ P2 cuối (`#37`, `#50`, `#38`, `#51`, `#20`, `#19`), hoàn chỉnh `python manage.py seed_demo` (`REQ-OPS-02`, gồm dữ liệu đơn hàng/ví/đối soát + quiz mạnh/yếu để Radar hiển thị đẹp) và triển khai P3 (`#9`, `#21`, `#39`, `#40`) sau khi P1/P2 đã xanh.
  - **23:59 Thứ Năm 14/01/2027:** **Đóng băng tính năng (Feature Freeze)** — cả **4 thành viên** nộp đủ phần báo cáo module (Phát nộp cả 2 cụm `accounts/AI/noti/ops` và `orders/payments`) theo `docs/02_quy_dinh_bao_cao/Cau_truc_bao_cao_do_an.md`.
- **Chặng 2 (Thứ Sáu 15/01 → Chủ nhật 17/01 — Regression, Báo cáo & Tổng duyệt Demo):**
  - Tuyệt đối **không thêm chức năng mới**; chỉ mở PR `fix/...` xử lý bug regression.
  - **Giang Anh** (chủ trì `#52`) phối hợp **Trang** chạy ma trận kiểm thử toàn hệ thống, test bộ câu hỏi mẫu chatbot, tổng hợp báo cáo đủ 4 thành viên, hoàn thiện slide, kịch bản demo và quay video dự phòng.
  - Phát merge bản ổn định từ `develop` vào `main`, gắn tag phát hành `v1.0`.

## Danh sách 11 GitHub Issues của Tuần 4 (`Milestone: Week 4`)

| Owner | Issues | Mã REQ | Ưu tiên |
|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | • **Cụm Orders/Payments** *(tiếp quản `DEC-010`)*: `#20` Hóa đơn PDF, lịch sử giao dịch xuất Excel & biểu đồ doanh thu Chart.js; `#19` Giới thiệu bạn bè (Referral); `#21` Tặng khóa học qua email (Gift Code)<br>• **Cụm AI/Ops:** `REQ-RADAR-07` chatbot hỏi điểm yếu; `#9` Gợi ý khóa liên quan & khóa học nổi bật; hoàn thiện `seed_demo` (`REQ-OPS-02`) & triển khai thử (`REQ-OPS-03`) | `REQ-PAY-08`–`10`, `REQ-ORDER-06`–`07`, `REQ-AI-08`, `REQ-RADAR-07`, `REQ-OPS-02`–`03` | P1 (`seed_demo`) → P2 (`#20`, `#19`, `RADAR-07`) → P3 (`#9`, `#21`) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | `#38` Sinh quiz ôn tập đúng chủ đề yếu (`generate_review_quiz`); `#40` Bài tập chương + AI nhận xét sơ bộ; `#39` Lớp học live Google Meet + `send_live_reminders` | `REQ-RADAR-06`, `REQ-COURSE-07`, `REQ-COURSE-08` | P2 (`#38`) → P3 (`#39`, `#40`) |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | `#50` Radar kiến thức (`get_topic_mastery`, Chart.js, AI nhận xét + fallback); `#51` Kế hoạch học cá nhân & Hoàn tiền thông minh (`<7 ngày, <20%`, gọi `refund_to_wallet`) *(+ phối hợp Giang Anh QA/báo cáo `#52`)* | `REQ-RADAR-03`–`05`, `REQ-LEARN-07`, `REQ-PAY-07` | P2 (`#50`, `#51`) |
| **Giang Anh** *(thành viên bổ sung `DEC-008`)* | `#37` Tạo app `lecturer`: Dashboard giảng viên thỉnh giảng, 70% `InstructorEarning` (`order_paid` & hoàn tiền) & duyệt rút tiền `PayoutRequest`; `#52` Kiểm thử toàn hệ thống, bộ câu hỏi mẫu chatbot, hợp nhất báo cáo 4 người & kịch bản demo *(phối hợp Trang)* | `REQ-INSTR-01`–`03`, `REQ-UI-05` | P1 (`#52`) + P2 (`#37`) |

## Phiếu nhiệm vụ chi tiết theo thành viên (Tuần 4 — 4 phiếu)

- **Đỗ Ngọc Phát:** [Nhiem_vu_Tuan4_Phat.md](./Nhiem_vu_Tuan4_Phat.md) — `#20` (**12/01**), `#19`, `REQ-RADAR-07`, `seed_demo` (**13/01**), `#9`, `#21` & báo cáo 2 cụm module (**14/01**), deploy & release `v1.0` (**15–17/01**)
- **Nguyễn Thị Yến Nhi:** [Nhiem_vu_Tuan4_Nhi.md](./Nhiem_vu_Tuan4_Nhi.md) — `#38` (**12/01**), `#40`, `#39` (**13–14/01**), báo cáo module (**14/01**), regression & demo (**15–17/01**)
- **Huỳnh Thị Kim Trang:** [Nhiem_vu_Tuan4_Trang.md](./Nhiem_vu_Tuan4_Trang.md) — `#50` (**12/01**), `#51` (**14/01**), báo cáo module (**14/01**) & phối hợp Giang Anh chạy `#52` (**15–17/01**)
- **Giang Anh:** [Nhiem_vu_Tuan4_GiangAnh.md](./Nhiem_vu_Tuan4_GiangAnh.md) — `#37` Dashboard GV & Payout (**11–13/01**), báo cáo module (**14/01**), chủ trì `#52` ma trận test, hợp nhất báo cáo 4 người, slide & tổng duyệt demo (**15–17/01**)

## Gate bàn giao cuối cùng (17/01/2027)

- Nhánh `main` chạy sạch `manage.py check`, `migrate`, `seed_demo` (chạy lặp không tạo trùng) và toàn bộ test suite trên PostgreSQL 16.
- Không còn secret/debug/dữ liệu thật/file tạm trong repo.
- Có đầy đủ báo cáo đồ án hợp nhất đủ toàn bộ module của 4 thành viên, slide, ma trận test, kịch bản demo và video dự phòng.
