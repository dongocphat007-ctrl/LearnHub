# Nhiệm vụ Tuần 4 — Huỳnh Thị Kim Trang

**Thời gian:** `11/01/2027 – 17/01/2027` *(Tuần 3/3 còn lại — Đóng băng 14/01, Báo cáo 4 người & Demo `v1.0`)*  
**App phụ trách:** `learning` (Skill Radar, Kế hoạch học, Hoàn tiền thông minh) & phối hợp Giang Anh QA/báo cáo `#52`  
**Issues Tuần 4 (`Milestone: Week 4`):** [#50](https://github.com/dongocphat007-ctrl/LearnHub/issues/50), [#51](https://github.com/dongocphat007-ctrl/LearnHub/issues/51) *(+ phối hợp Giang Anh trên `#52`)*

## 1. Mốc cứng trong Tuần 4

| Mốc | Nội dung bắt buộc |
|---|---|
| **12/01** | Hoàn thiện `#50` (Biểu đồ Radar Chart.js + 3 vùng yếu nhất + AI gợi ý ôn tập có fallback theo luật). |
| **23:59 Thứ Năm 14/01** | **ĐÓNG BĂNG TÍNH NĂNG (Feature Freeze):** hoàn thiện `#51` (Kế hoạch học cá nhân + Hoàn tiền thông minh gọi `refund_to_wallet`) & nộp phần báo cáo module `learning` cho Giang Anh tổng hợp theo `Cau_truc_bao_cao_do_an.md`. |
| **15/01 – 17/01** | **Không thêm chức năng mới.** Phối hợp Giang Anh chạy ma trận kiểm thử (`#52`), fix bug regression `learning`/Radar, rà soát báo cáo 4 người, slide & tổng duyệt demo `v1.0`. |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 11/01 — Thứ Ba 12/01 (`#50` — `REQ-RADAR-03`, `REQ-RADAR-04`, `REQ-RADAR-05`):**
  - Dựng trang biểu đồ Radar bằng Chart.js theo từng `Topic` dựa trên `get_topic_mastery(user, course)`; hiển thị danh sách 3 vùng yếu nhất kèm bài học cần xem lại, số flashcard đến hạn và nút «Ôn vùng yếu» nối vào `generate_review_quiz` của Nhi (`#38`).
  - Tích hợp AI nhận xét kết quả radar (`REQ-RADAR-05`): **chỉ gửi bảng điểm theo topic, không gửi PII**; AI trả 3–4 câu nhắc bài học có thật trong CSDL; lỗi/timeout AI rơi về fallback theo luật (liệt kê bài của topic yếu nhất).
  - Mở PR `feature/learning-knowledge-radar` vào `develop`.
- **Thứ Tư 13/01 — Thứ Năm 14/01 (`#51` — `REQ-LEARN-07`, `REQ-PAY-07` & Báo cáo module):**
  - Kế hoạch học cá nhân (`REQ-LEARN-07`): chọn số buổi/tuần, khung giờ học, hiển thị lịch tuần, bật/tắt nhắc lịch; lệnh gửi email nhắc học & nhắc sắp đứt streak theo lịch.
  - Hoàn tiền thông minh (`REQ-PAY-07`): form yêu cầu hoàn tiền; kiểm tra trong `transaction.atomic()` đúng chủ đơn, trong **7 ngày** kể từ lúc mua, tiến độ `get_progress_percent() < 20%`, mỗi đơn hoàn tối đa 1 lần → hợp lệ thì gọi `payments.services.wallet_service.refund_to_wallet(order)` của Phát và thu hồi `Enrollment` (`is_active=False`); không hợp lệ báo rõ lý do.
  - Mở PR `feature/learning-studyplan-smart-refund` vào `develop` trước **23:59 ngày 14/01**; nộp phần báo cáo module `learning` cho Giang Anh tổng hợp.
- **Thứ Sáu 15/01 — Chủ nhật 17/01 (Phối hợp `#52` Regression, Báo cáo & Tổng duyệt Demo):**
  - Cùng Giang Anh chạy kiểm thử hồi quy luồng học tập, Quiz, Chứng chỉ QR, Radar và Hoàn tiền trên PostgreSQL 16; sửa lỗi phát sinh qua PR `fix/...`.
  - Hỗ trợ rà soát báo cáo đồ án hợp nhất 4 thành viên, hoàn thiện slide phần Học tập/Skill Radar và tham gia tổng duyệt demo `v1.0`.

## 3. Tiêu chí nghiệm thu (DoD)
- Test payload gửi AI Radar không chứa email/SĐT; test fallback khi AI lỗi; test hoàn tiền chặn khi `>= 20%`, `> 7 ngày` hoặc hoàn lần 2; báo cáo module `learning` đầy đủ sơ đồ, kịch bản và bằng chứng test.
