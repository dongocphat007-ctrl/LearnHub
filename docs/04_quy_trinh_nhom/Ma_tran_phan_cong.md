# Ma trận phụ trách chức năng

> **Lịch bàn giao đã cập nhật theo DEC-006 (27/12/2026):** Rút gọn từ 10 tuần xuống còn **3 tuần còn lại** (`Week 2`: 28/12–03/01, `Week 3`: 04/01–10/01, `Week 4`: 11/01–17/01; đóng băng tính năng `14/01/2027`).

| Thành viên | Phạm vi chính | REQ chính | Mốc bàn giao (lịch rút gọn 3 tuần) |
|---|---|---|---|
| Đỗ Ngọc Phát — nhóm trưởng | accounts, chatbot, notifications, core, ops | AUTH; AI-01–05/08; RADAR-07; NOTI; OPS | `role_required` **29/12 (W2)**, `ask_ai()` **01/01 (W2)**, `create_notification()` **03/01 (W2)**, `/chatbot/ask/` **06/01 (W3)**; repo/review/deploy |
| Nguyễn Thị Yến Nhi | courses, quiz, giảng viên | COURSE, INSTR, AI-06/07, RADAR-01/06 | Chốt Course/Lesson/Quiz & `get_published_courses()` **31/12 (W2)**; Quiz AI/Flashcard/Dashboard **10/01 (W3)**; `generate_review_quiz` **13/01 (W4)** |
| Nguyễn Phan Minh Hiếu | orders, payments | ORDER, PAY-01–06/08–10 | `order_paid` **03/01 (W2)**; `get_effective_price()` & `refund_to_wallet()` **10/01 (W3)**; Hóa đơn/Excel/Doanh thu **13/01 (W4)** |
| Huỳnh Thị Kim Trang | learning, UI, QA/báo cáo | LEARN, GAMI, UI, PAY-07, RADAR-02–05 | `Enrollment`/`LessonProgress`/`QuizAttempt` **30/12 (W2)**; `get_progress_percent()` **03/01 (W2)**; `get_topic_mastery()` **09/01 (W3)**; test matrix/report/demo **15–17/01 (W4)** |

Mỗi REQ có đúng một owner chính. API/schema giao nhau phải ghi contract và ngày bàn giao trong issue. Owner model/migration là người duy nhất sửa migration của app đó. Phần chat UI do Trang sở hữu; chatbot API/service do Phát sở hữu. Các REQ Radar chia theo mã ở bảng trên.
