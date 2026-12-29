# Nhiệm vụ Tuần 4 — Giang Anh *(Thành viên bổ sung theo `DEC-008`)*

**Thời gian:** `11/01/2027 – 17/01/2027` *(Tuần 3/3 còn lại — Đóng băng 14/01, Hợp nhất Báo cáo 4 người & Demo `v1.0`)*  
**App phụ trách:** `lecturer` *(app mới)*, `ui`, chủ trì QA kiểm thử toàn hệ thống & tổng hợp báo cáo *(phối hợp Trang)*  
**Issues Tuần 4 (`Milestone: Week 4`):** [#37](https://github.com/dongocphat007-ctrl/LearnHub/issues/37), [#52](https://github.com/dongocphat007-ctrl/LearnHub/issues/52)

## 1. Mốc cứng trong Tuần 4

| Mốc | Nội dung bắt buộc |
|---|---|
| **13/01** | Hoàn thiện `#37` (`backend/lecturer/`): Dashboard giảng viên thỉnh giảng, thu nhập 70% `InstructorEarning` (bắt `order_paid` idempotent + thu hồi khi hoàn tiền) & luồng duyệt rút tiền `PayoutRequest`. |
| **23:59 Thứ Năm 14/01** | **ĐÓNG BĂNG TÍNH NĂNG (Feature Freeze)** & thu đủ phần báo cáo module của cả **4 thành viên** (Phát nộp cả 2 cụm, Nhi, Trang, Giang Anh) theo `Cau_truc_bao_cao_do_an.md`. |
| **15/01 – 17/01** | **Không thêm chức năng mới.** Chủ trì `#52` (`REQ-UI-05`) cùng Trang: chạy ma trận test toàn hệ thống, bộ câu hỏi mẫu chatbot, hợp nhất báo cáo đồ án 4 thành viên, hoàn thiện slide & tổng duyệt demo `v1.0`. |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 11/01 — Thứ Tư 13/01 (`#37` — `REQ-INSTR-01`, `REQ-INSTR-02`, `REQ-INSTR-03`, P2 ưu tiên số 1):**
  - Tạo app mới `backend/lecturer/` (chỉ Giang Anh tạo migration cho `lecturer`, không đụng migration `courses` hay `payments`).
  - Định nghĩa model `InstructorEarning` (unique theo `(order_item)` hoặc `idempotency_key` để chống ghi trùng 70% khi signal `order_paid` phát lặp; có trạng thái `earned` / `reversed` để thu hồi khi đơn hoàn tiền qua `refund_to_wallet` của Phát) và `PayoutRequest` (`pending` / `approved` / `rejected`, bắt buộc `rejection_reason` khi từ chối).
  - Dashboard giảng viên thỉnh giảng (`@role_required("instructor", "admin")`): chỉ truy vấn khóa thuộc `course.instructor == request.user` (chặn xem số liệu giảng viên khác); hiển thị hồ sơ giảng viên thỉnh giảng từ `InstructorProfile` (`DEC-007`), số học viên, doanh thu, điểm đánh giá trung bình (từ `community.CourseReview`) và số dư khả dụng.
  - Luồng rút tiền `PayoutRequest`: kiểm tra số tiền rút `<=` số dư khả dụng; Admin duyệt/từ chối và trừ số dư trong `transaction.atomic()` + `select_for_update()` đúng 1 lần + gửi `create_notification()` cho giảng viên.
  - Mở PR `feature/lecturer-dashboard-earnings-payout` vào `develop` chậm nhất **13/01**.
- **Thứ Năm 14/01 (Đóng băng tính năng & Nộp/thu báo cáo 4 người):**
  - Hoàn thiện phần báo cáo module của mình (`ui`, `community`, `gamification`, `lecturer`), thu đủ phần báo cáo của Phát (2 cụm), Nhi, Trang trước **23:59 ngày 14/01**.
- **Thứ Sáu 15/01 — Thứ Bảy 16/01 (`#52` — `REQ-UI-05`, chủ trì cùng Trang):**
  - Chạy ma trận kiểm thử toàn hệ thống trên PostgreSQL 16 (happy path + quyền/ownership 403/404 + replay webhook/payout/XP + responsive desktop & mobile), mở issue `type:bug` để từng owner fix qua PR `fix/...`.
  - Cùng Phát & Trang chạy và lưu bằng chứng bộ câu hỏi mẫu kiểm thử Chatbot AI (tư vấn khóa thật, tra đơn chính mình, chặn tra đơn người khác, hỏi điểm yếu Radar, câu lạc đề gia sư bài học, hết quota).
  - Hợp nhất báo cáo đồ án đủ toàn bộ phân hệ của 4 thành viên theo đúng `docs/02_quy_dinh_bao_cao/Cau_truc_bao_cao_do_an.md`.
- **Chủ nhật 17/01 (Slide & Tổng duyệt Demo `v1.0`):**
  - Hoàn thiện slide thuyết trình, kịch bản demo end-to-end (chạy trên dữ liệu `seed_demo`) và tổng duyệt cùng cả 4 thành viên; hỗ trợ quay video demo dự phòng.

## 3. Tiêu chí nghiệm thu (DoD)
- Test `order_paid` bắn lặp 2 lần chỉ tạo 1 `InstructorEarning` bằng đúng 70%; test thu hồi thu nhập khi đơn hoàn tiền; test chặn rút quá số dư & duyệt lặp 2 lần chỉ trừ 1 lần; test chặn giảng viên xem dashboard người khác (403); báo cáo hợp nhất đủ toàn bộ phân hệ, không thiếu chương mục.
