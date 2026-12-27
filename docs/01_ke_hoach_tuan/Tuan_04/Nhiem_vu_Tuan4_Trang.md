# Nhiệm vụ Tuần 4 — Huỳnh Thị Kim Trang

**Thời gian:** `11/01/2027 – 17/01/2027` *(Tuần 3/3 còn lại — Đóng băng 14/01, Hợp nhất Báo cáo & Demo `v1.0`)*  
**App phụ trách:** `learning`, `ui`, QA kiểm thử toàn hệ thống & tổng hợp báo cáo  
**Issues Tuần 4 (`Milestone: Week 4`):** [#50](https://github.com/dongocphat007-ctrl/LearnHub/issues/50), [#51](https://github.com/dongocphat007-ctrl/LearnHub/issues/51), [#52](https://github.com/dongocphat007-ctrl/LearnHub/issues/52)

## 1. Mốc cứng trong Tuần 4

| Mốc | Nội dung bắt buộc |
|---|---|
| **13/01** | Hoàn thiện `#50` (Biểu đồ Radar Chart.js + 3 vùng yếu + AI gợi ý ôn tập có fallback) và `#51` (Kế hoạch học cá nhân + Hoàn tiền thông minh gọi `refund_to_wallet`). |
| **23:59 Thứ Năm 14/01** | **ĐÓNG BĂNG TÍNH NĂNG (Feature Freeze)** & thu đủ phần báo cáo module của cả 4 thành viên theo `Cau_truc_bao_cao_do_an.md`. |
| **15/01 – 17/01** | Hoàn thiện `#52` (`REQ-UI-05`): ma trận kiểm thử toàn hệ thống, bộ câu hỏi mẫu test chatbot, báo cáo đồ án hợp nhất, slide & kịch bản demo. |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 11/01 — Thứ Ba 12/01 (`#50` — `REQ-RADAR-03`, `REQ-RADAR-04`, `REQ-RADAR-05`):**
  - Dựng trang biểu đồ Radar bằng Chart.js theo từng `Topic` dựa trên `get_topic_mastery(user, course)`; hiển thị danh sách 3 vùng yếu nhất kèm bài học cần xem lại, số flashcard đến hạn và nút «Ôn vùng yếu» nối vào `generate_review_quiz` của Nhi (`#38`).
  - Tích hợp AI nhận xét kết quả radar (`REQ-RADAR-05`): **chỉ gửi bảng điểm theo topic, không gửi PII**; AI trả 3–4 câu nhắc bài học có thật trong CSDL; lỗi/timeout AI rơi về fallback theo luật (liệt kê bài của topic yếu nhất).
  - Mở PR `feature/learning-knowledge-radar` vào `develop`.
- **Thứ Tư 13/01 — Thứ Năm 14/01 (`#51` — `REQ-LEARN-07`, `REQ-PAY-07`):**
  - Kế hoạch học cá nhân (`REQ-LEARN-07`): chọn số buổi/tuần, khung giờ học, hiển thị lịch tuần, bật/tắt nhắc lịch; lệnh gửi email nhắc học & nhắc sắp đứt streak theo lịch.
  - Hoàn tiền thông minh (`REQ-PAY-07`): form yêu cầu hoàn tiền; kiểm tra trong `transaction.atomic()` đúng chủ đơn, trong **7 ngày** kể từ lúc mua, tiến độ `get_progress_percent() < 20%`, mỗi đơn hoàn tối đa 1 lần → hợp lệ thì gọi `payments.services.refund_to_wallet(order)` của Hiếu và thu hồi `Enrollment`; không hợp lệ báo rõ lý do.
  - Mở PR `feature/learning-studyplan-smart-refund` vào `develop` trước **23:59 ngày 14/01**; thu phần báo cáo của Phát, Hiếu, Nhi.
- **Thứ Sáu 15/01 — Thứ Bảy 16/01 (`#52` — `REQ-UI-05` Kiểm thử & Báo cáo):**
  - Chạy ma trận kiểm thử toàn hệ thống (happy path + quyền/ownership + nhánh lỗi/replay + responsive desktop/mobile) và mở issue `type:bug` nếu phát hiện lỗi regression.
  - Hoàn thiện bộ câu hỏi mẫu kiểm thử Chatbot AI (tư vấn khóa thật, tra đơn của mình, chặn tra đơn người khác, hỏi điểm yếu Radar, ngoài phạm vi bài học, hết quota).
  - Hợp nhất báo cáo đồ án đủ 4 module đúng cấu trúc `docs/02_quy_dinh_bao_cao/Cau_truc_bao_cao_do_an.md`.
- **Chủ nhật 17/01 (Slide & Tổng duyệt Demo):**
  - Hoàn thiện slide thuyết trình, kịch bản demo end-to-end (dùng `seed_demo`) và tổng duyệt cùng cả 4 thành viên.

## 3. Tiêu chí nghiệm thu (DoD)
- Test payload gửi AI Radar không chứa email/SĐT; test fallback khi AI lỗi; test hoàn tiền chặn khi `>= 20%`, `> 7 ngày` hoặc hoàn lần 2; báo cáo & kịch bản demo kiểm duyệt sạch không thiếu chương mục.
