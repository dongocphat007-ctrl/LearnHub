# Chỉ mục workflow chức năng

Mỗi file `EPIC-*.md` có luồng cấp module và từng REQ riêng (actor, owner, tuần, acceptance, bước xử lý và nhánh lỗi). SRS là chuẩn nội dung; khi acceptance hoặc owner đổi phải cập nhật cùng issue và decision log (`DEC-008`, `DEC-010`).

| File | Phạm vi | Owner chính (4 thành viên hiện hành) |
|---|---|---|
| EPIC-AUTH.md | Đăng ký/cấp user, đăng nhập, role, hồ sơ, user admin | Phát |
| EPIC-COURSE.md | Course/lesson, duyệt, học thử, Q&A (`community`), bài tập, live | Nhi / Giang Anh (`REQ-COURSE-06`) |
| EPIC-INSTR.md | Dashboard giảng viên thỉnh giảng, thu nhập 70% và payout (`lecturer`) | Giang Anh (`DEC-008`) |
| EPIC-AI.md | AI service, chatbot, roadmap, tutor, quiz/flashcard, gợi ý | Phát / Nhi theo từng REQ |
| EPIC-ORDER.md | Cart, order, voucher, `.edu.vn`, combo/flash sale, referral, gift | Phát *(tiếp quản theo `DEC-010`)* |
| EPIC-PAY.md | SePay/QR, wallet, invoice, reconciliation, doanh thu, refund | Phát *(tiếp quản `DEC-010`)* / Trang (`REQ-PAY-07`) |
| EPIC-LEARN.md | Enrollment, progress, quiz attempt, review/wishlist (`community`), notes, planner | Trang / Giang Anh (`REQ-LEARN-04/05`) |
| EPIC-GAMI.md | XP, level, badge, streak, leaderboard (`gamification`), certificate (`learning`) | Giang Anh (`01–03`) / Trang (`04`) |
| EPIC-RADAR.md | Topic, mastery, radar, review quiz, chatbot context | Nhi / Trang / Phát theo từng REQ |
| EPIC-NOTI.md | In-app/email notification | Phát |
| EPIC-UI.md | Public pages, `SearchVector`, responsive, chat UI, QA/report | Giang Anh *(phối hợp Trang ở `REQ-UI-05`)* |
| EPIC-OPS.md | Setup, demo seed, deployment | Phát |

AI coding task phải mở workflow theo REQ ID, không chỉ theo tên EPIC.
