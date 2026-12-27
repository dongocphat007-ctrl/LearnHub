# Nhiệm vụ Tuần 4 — Đỗ Ngọc Phát (Nhóm trưởng)

**Thời gian:** `11/01/2027 – 17/01/2027` *(Tuần 3/3 còn lại — Đóng băng 14/01, Báo cáo & Demo `v1.0`)*  
**App phụ trách:** `chatbot`, `ops`, báo cáo module & điều phối phát hành  
**Issues Tuần 4 (`Milestone: Week 4`):** [#9](https://github.com/dongocphat007-ctrl/LearnHub/issues/9) *(+ `REQ-RADAR-07`, hoàn thiện `REQ-OPS-02` `seed_demo`, triển khai thử `REQ-OPS-03`)*

## 1. Mốc cứng trong Tuần 4

| Mốc | Nội dung bắt buộc |
|---|---|
| **13/01** | Hoàn thiện `python manage.py seed_demo` (idempotent, đủ user 3 vai trò, khóa học, đơn mẫu & học viên có dữ liệu quiz mạnh/yếu để biểu đồ Radar đẹp) + tích hợp `REQ-RADAR-07` vào chatbot. |
| **23:59 Thứ Năm 14/01** | **ĐÓNG BĂNG TÍNH NĂNG (Feature Freeze)** & nộp phần báo cáo module (`accounts`, `chatbot`, `notifications`, `core`, `ops`) cho Trang theo `Cau_truc_bao_cao_do_an.md`. |
| **15/01 – 17/01** | **Không thêm chức năng mới.** Chỉ fix bug regression, triển khai thử (`REQ-OPS-03`), quay video demo dự phòng, review/merge `develop` → `main` gắn tag `v1.0`. |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 11/01 — Thứ Ba 12/01 (`REQ-RADAR-07` & `#9` — `REQ-AI-08`):**
  - Tích hợp `get_topic_mastery()` (Trang bàn giao `09/01`) vào Chatbot để trả lời câu hỏi «mình đang yếu phần nào?» theo đúng `request.user` (chưa đủ dữ liệu thì nói rõ, không đoán).
  - Nếu toàn bộ P1/P2 của bạn đã pass test: hoàn thiện `#9` (gợi ý khóa liên quan theo danh mục/khóa đã mua, loại bỏ khóa đã sở hữu; mục «Khóa học hot» theo số học viên mới 30 ngày bằng truy vấn PostgreSQL).
  - Mở PR `feature/chatbot-radar-and-recommendations` vào `develop`.
- **Thứ Tư 13/01 — Thứ Năm 14/01 (`REQ-OPS-02` `seed_demo`, Review & Báo cáo module):**
  - Hoàn chỉnh lệnh `python manage.py seed_demo` chạy lặp không trùng dữ liệu, sinh đủ kịch bản demo cho cả 4 thành viên (đặc biệt học viên có lịch sử quiz/flashcard để Radar hiện rõ vùng mạnh/yếu).
  - Review & merge toàn bộ PR cuối của Hiếu, Nhi, Trang trước **23:59 ngày 14/01** (đóng băng tính năng).
  - Viết và nộp phần báo cáo module của mình cho Trang tổng hợp.
- **Thứ Sáu 15/01 — Thứ Bảy 16/01 (`REQ-OPS-03` & Regression):**
  - Xử lý bug regression theo ma trận test của Trang (`#52`); kiểm tra sạch repo (không secret, không `DEBUG=True` bản deploy, không file tạm).
  - Triển khai thử bản staging/demo (key chỉ qua biến môi trường) và chạy smoke-test toàn bộ luồng E2E.
- **Chủ nhật 17/01 (Release `v1.0` & Tổng duyệt Demo):**
  - Tổng duyệt kịch bản demo cùng cả nhóm, quay sẵn video demo dự phòng.
  - Merge bản ổn định cuối cùng từ `develop` vào `main` và gắn tag phát hành `v1.0`.

## 3. Tiêu chí nghiệm thu (DoD)
- `seed_demo` chạy 2 lần liên tiếp không trùng bản ghi; chatbot không đoán khi chưa đủ dữ liệu Radar; nhánh `main` pass 100% check + migrate + test suite trên PostgreSQL 16.
