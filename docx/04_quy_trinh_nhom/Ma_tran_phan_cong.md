# Ma trận phụ trách chức năng

| Thành viên | Phạm vi chính | REQ chính | Bàn giao |
|---|---|---|---|
| Đỗ Ngọc Phát — nhóm trưởng | accounts, chatbot, notifications, core, ops | AUTH; AI-01–05/08; NOTI; OPS | `role_required` T2, `ask_ai()` T3, `create_notification()` T4; repo/review/deploy |
| Nguyễn Thị Yến Nhi | courses, quiz, giảng viên | COURSE, INSTR, AI-06/07, RADAR-01/06 | Course/Lesson/Quiz cuối T2; `get_published_courses()` T3 |
| Nguyễn Phan Minh Hiếu | orders, payments | ORDER, PAY-01–06/08–10 | `order_paid` T5; `refund_to_wallet()` trước 14/02 |
| Huỳnh Thị Kim Trang | learning, UI, QA/báo cáo | LEARN, GAMI, UI, PAY-07, RADAR-02–05 | Enrollment cuối T2; `get_progress_percent()` T4; test matrix/report |

Mỗi REQ có đúng một owner chính. API/schema giao nhau phải ghi contract và ngày bàn giao trong issue. Owner model/migration là người duy nhất sửa migration của app đó. Phần chat UI do Trang sở hữu; chatbot API/service do Phát sở hữu. Các REQ Radar chia theo mã ở bảng trên.

