# Nhiệm vụ Tuần 3 — Nguyễn Thị Yến Nhi

**Thời gian:** `04/01/2027 – 10/01/2027` *(Tuần 2/3 còn lại theo `DEC-006`)*  
**App phụ trách:** `courses` (gồm quiz, flashcard & giảng viên)  
**Issues Tuần 3 (`Milestone: Week 3`):** [#34](https://github.com/dongocphat007-ctrl/LearnHub/issues/34), [#35](https://github.com/dongocphat007-ctrl/LearnHub/issues/35), [#36](https://github.com/dongocphat007-ctrl/LearnHub/issues/36), [#37](https://github.com/dongocphat007-ctrl/LearnHub/issues/37)

## 1. Hạn bàn giao bắt buộc trong Tuần 3

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **06/01** | AI sinh quiz (5 câu + đáp án đúng + tự gán `Topic`) & tóm tắt bài học (`#34` — P1), giảng viên review/sửa trước xuất bản. | Trang (`#44`, `#50` Radar) |
| **08/01** | Dữ liệu mức nhớ `Flashcard` theo `(user, topic)` (`#36`) để Trang gộp tính `get_topic_mastery()` ngày `09/01`. | Trang (`#50` — `REQ-RADAR-03`) |
| **10/01** | Dashboard giảng viên + ghi nhận 70% thu nhập `InstructorEarning` từ `order_paid` + duyệt rút tiền `PayoutRequest` (`#37`). | Cả nhóm (Demo Tuần 3) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 04/01 — Thứ Tư 06/01 (`#34` — `REQ-AI-06`, `REQ-RADAR-01`, P1 ưu tiên số 1):**
  - Nút «Tạo bằng AI» trong trang soạn bài của Giảng viên: kiểm tra ownership (`course.instructor == request.user`), nếu bài đã có quiz/tóm tắt AI trong DB thì trả bản đã lưu, không gọi lại AI.
  - Gọi `core.ai_service.ask_ai()` (Phát bàn giao `01/01`) sinh đoạn tóm tắt + 5 câu trắc nghiệm kèm đáp án đúng và tự gán `Question.topic` (theo danh sách `Topic` của khóa).
  - Lưu ở trạng thái nháp (`is_published=False`, `is_ai_generated=True`) cho Giảng viên chỉnh sửa câu hỏi, đáp án, `Topic` trước khi xuất bản; fallback thân thiện khi AI lỗi/timeout.
  - Mở PR `feature/courses-ai-quiz-topic` vào `develop`.
- **Thứ Năm 07/01 (`#35` — `REQ-COURSE-06`):**
  - Hỏi đáp (Q&A) dưới mỗi bài học: chỉ học viên có `Enrollment` hiệu lực và giảng viên chủ khóa được hỏi/trả lời (người ngoài trả 403); chỉ chủ khóa đánh dấu `is_resolved=True`; gọi `create_notification()` khi có câu trả lời mới.
  - Mở PR `feature/courses-lesson-qa` vào `develop`.
- **Thứ Sáu 08/01 (`#36` — `REQ-AI-07`):**
  - Flashcard AI từ bài học: gọi `ask_ai()` sinh 8–10 thẻ hỏi–đáp lưu CSDL; mỗi thẻ theo học viên lưu `next_review_at` và mức nhớ (spaced repetition: nhớ tốt giãn xa hơn, quên hiện sớm hơn); chỉ hiện thẻ đến hạn; cung cấp query/helper mức nhớ flashcard theo `Topic` cho Trang.
  - Mở PR `feature/courses-ai-flashcards` vào `develop`.
- **Thứ Bảy 09/01 — Chủ nhật 10/01 (`#37` — `REQ-INSTR-01`, `REQ-INSTR-02`, `REQ-INSTR-03`):**
  - Listener bắt signal `payments.signals.order_paid` của Hiếu ghi nhận `InstructorEarning` = **70% doanh thu** theo cơ chế idempotent (signal phát lặp không ghi trùng) và thu hồi khi đơn hoàn tiền.
  - Dashboard giảng viên: chỉ hiện các khóa của chính `request.user` (số học viên, doanh thu, điểm đánh giá trung bình, số dư khả dụng).
  - Luồng `PayoutRequest`: không cho rút quá số dư khả dụng; trạng thái `pending` / `approved` / `rejected` (Admin từ chối bắt buộc lý do); duyệt và trừ số dư trong `transaction.atomic()` + `select_for_update()` đúng 1 lần.
  - Mở PR `feature/courses-instructor-dashboard-payout` vào `develop`.

## 3. Tiêu chí nghiệm thu (DoD)
- Mọi thay đổi model mới tạo migration `0003_+`, không sửa migration đã merge.
- Test mock `ask_ai` (không gọi lại AI lần 2, fallback khi lỗi), test `order_paid` bắn 2 lần chỉ ghi 1 `InstructorEarning`, test chặn rút quá số dư và chặn giảng viên xem khóa người khác.
