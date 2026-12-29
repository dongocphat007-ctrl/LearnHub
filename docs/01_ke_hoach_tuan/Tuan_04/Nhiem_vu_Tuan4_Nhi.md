# Nhiệm vụ Tuần 4 — Nguyễn Thị Yến Nhi

**Thời gian:** `11/01/2027 – 17/01/2027` *(Tuần 3/3 còn lại — Đóng băng 14/01, Báo cáo 4 người & Demo `v1.0`)*  
**App phụ trách:** `courses` (quiz ôn vùng yếu, bài tập, lớp live), báo cáo module & kiểm thử hồi quy  
**Issues Tuần 4 (`Milestone: Week 4`):** [#38](https://github.com/dongocphat007-ctrl/LearnHub/issues/38), [#40](https://github.com/dongocphat007-ctrl/LearnHub/issues/40), [#39](https://github.com/dongocphat007-ctrl/LearnHub/issues/39)

## 1. Mốc cứng trong Tuần 4

| Mốc | Nội dung bắt buộc |
|---|---|
| **12/01** | Hoàn thiện & bàn giao `generate_review_quiz(user, topic)` (`#38` — P2) để nối trực tiếp với nút «Ôn vùng yếu» trên biểu đồ Radar của Trang (`#50`). |
| **23:59 Thứ Năm 14/01** | **ĐÓNG BĂNG TÍNH NĂNG (Feature Freeze)** & nộp phần báo cáo module (`courses`, `quiz`) cho Giang Anh tổng hợp theo `Cau_truc_bao_cao_do_an.md`. |
| **15/01 – 17/01** | **Không thêm chức năng mới.** Chỉ sửa lỗi regression, kiểm tra chéo với Phát & Giang Anh, tổng duyệt demo luồng Giảng viên, AI Quiz & Radar ôn vùng yếu. |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 11/01 — Thứ Ba 12/01 (`#38` — `REQ-RADAR-06`, P2 ưu tiên số 1):**
  - Xây dựng `courses/services.py::generate_review_quiz(user, topic)`: xác minh `Enrollment`, ưu tiên lấy 5 câu thuộc `topic` mà học viên chưa làm (dựa vào `QuizAttempt`/`AttemptAnswer` của Trang); nếu thiếu mới gọi `ask_ai()` sinh bổ sung và lưu vào CSDL để không gọi lại AI lần sau.
  - Phối hợp Trang nối nút «Ôn vùng yếu» từ trang Radar (`#50`) → làm xong điểm `topic` trên Radar tự cập nhật.
  - Mở PR `feature/courses-radar-review-quiz` vào `develop`.
- **Thứ Tư 13/01 — Thứ Năm 14/01 (`#40` & `#39` — P3 sau khi P1/P2 xanh + Báo cáo module):**
  - `#40` (`REQ-COURSE-07`): Bài tập theo `Section`, học viên đã mua nộp văn bản/tệp trước hạn, Giảng viên chấm điểm & nhận xét; nút «AI nhận xét sơ bộ» **chỉ giảng viên thấy và chỉ là gợi ý tham khảo, không tự chấm điểm**.
  - `#39` (`REQ-COURSE-08`, bám sát `DEC-009`): Model `LiveSession` (khóa gắn nhãn `Học trực tiếp`, giờ bắt đầu, link Google Meet; ẩn link ở backend với user chưa có `Enrollment`) + management command `python manage.py send_live_reminders` nhắc email trước 30 phút (idempotent không gửi trùng).
  - Mở PR trước **23:59 ngày 14/01**; viết và nộp phần báo cáo module cho Giang Anh tổng hợp.
- **Thứ Sáu 15/01 — Chủ nhật 17/01 (Regression & Tổng duyệt Demo):**
  - Kiểm thử hồi quy toàn bộ luồng `courses` (CRUD, duyệt khóa, học thử, AI quiz/flashcard, review quiz, bài tập, live) trên PostgreSQL 16; sửa bug qua PR `fix/...`.
  - Tham gia tổng duyệt demo và kiểm tra slide phần Khóa học, AI Quiz & Giảng viên.

## 3. Tiêu chí nghiệm thu (DoD)
- Test `generate_review_quiz` ưu tiên câu chưa làm + không gọi lại AI; test học viên không thấy/không gọi được AI nhận xét bài tập; test `send_live_reminders` chạy lặp không gửi email trùng và ẩn link Google Meet khi chưa có `Enrollment`.
