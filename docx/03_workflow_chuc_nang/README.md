# Chỉ mục workflow chức năng

Mỗi file `EPIC-*.md` có luồng cấp module và từng REQ riêng (actor, owner, tuần, acceptance, bước xử lý và nhánh lỗi). SRS là chuẩn nội dung; khi acceptance đổi phải cập nhật cùng issue và decision log.

| File | Phạm vi | Owner chính |
|---|---|---|
| EPIC-AUTH.md | Đăng ký, đăng nhập, role, hồ sơ, user admin | Phát |
| EPIC-COURSE.md | Course/lesson, duyệt, học thử, Q&A, bài tập, live | Nhi |
| EPIC-INSTR.md | Dashboard, thu nhập và payout | Nhi |
| EPIC-AI.md | AI service, chatbot, roadmap, tutor, quiz/flashcard, gợi ý | Phát / Nhi theo từng REQ |
| EPIC-ORDER.md | Cart, order, voucher, combo, referral, gift | Hiếu |
| EPIC-PAY.md | SePay/QR, wallet, invoice, reconciliation, refund | Hiếu / Trang theo từng REQ |
| EPIC-LEARN.md | Enrollment, progress, quiz attempt, review, wishlist, notes, planner | Trang |
| EPIC-GAMI.md | XP, level, badge, streak, leaderboard, certificate | Trang |
| EPIC-RADAR.md | Topic, mastery, radar, review quiz, chatbot context | Nhi / Trang / Phát theo từng REQ |
| EPIC-NOTI.md | In-app/email notification | Phát |
| EPIC-UI.md | Public pages, search, responsive, chat UI, QA/report | Trang |
| EPIC-OPS.md | Setup, demo seed, deployment | Phát |

AI coding task phải mở workflow theo REQ ID, không chỉ theo tên EPIC.
