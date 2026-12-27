# GitHub Issues — Huỳnh Thị Kim Trang (`learning`, `ui`, QA/báo cáo)

Các issue dưới đây bao phủ toàn bộ phạm vi phụ trách của **Huỳnh Thị Kim Trang** (`EPIC-UI`: `REQ-UI-01`–`05`; `EPIC-LEARN`: `REQ-LEARN-01`–`07`; `EPIC-GAMI`: `REQ-GAMI-01`–`04`; `EPIC-RADAR`: `REQ-RADAR-02`–`05`; `EPIC-PAY`: `REQ-PAY-07`), tuân thủ mẫu bắt buộc trong `AGENTS.md`.

> **Trạng thái đăng GitHub:** Đã tạo đầy đủ **12 issues (`#24`, `#42`–`#52`)** trên `dongocphat007-ctrl/LearnHub`, gắn nhãn `module:ui` / `module:learning` và gán cho `@tranghuynhitwork-prog`.

## Bảng tổng hợp

| # | GitHub Issue | Tiêu đề | REQ | Ưu tiên | Milestone |
|---|---|---|---|---|---|
| 1 | [#24](https://github.com/dongocphat007-ctrl/LearnHub/issues/24) | `[T1][Foundation] ERD Enrollment/Progress, base.html và khung giao diện Trang chủ, Danh sách, Chi tiết khóa học` | Foundation T1 / `REQ-UI-01` | P1 | `Week 1` |
| 2 | [#43](https://github.com/dongocphat007-ctrl/LearnHub/issues/43) | `[LEARN-01][LEARN-02] Model Enrollment/LessonProgress, trang học bài & get_progress_percent()` | `REQ-LEARN-01`, `REQ-LEARN-02` | P1 | `Week 2` |
| 3 | [#42](https://github.com/dongocphat007-ctrl/LearnHub/issues/42) | `[UI-01][UI-02][UI-03] Kết nối dữ liệu thật Course, tìm kiếm SearchVector PostgreSQL & responsive` | `REQ-UI-01`, `REQ-UI-02`, `REQ-UI-03` | P1 | `Week 2` |
| 4 | [#44](https://github.com/dongocphat007-ctrl/LearnHub/issues/44) | `[LEARN-03][RADAR-02] Làm quiz chấm điểm tự động & lưu chi tiết QuizAttempt/AttemptAnswer` | `REQ-LEARN-03`, `REQ-RADAR-02` | P1 | `Week 2` |
| 5 | [#45](https://github.com/dongocphat007-ctrl/LearnHub/issues/45) | `[LEARN-04][LEARN-05] Đánh giá sao, bình luận khóa học & danh sách yêu thích (Wishlist)` | `REQ-LEARN-04`, `REQ-LEARN-05` | P1 | `Week 2` |
| 6 | [#46](https://github.com/dongocphat007-ctrl/LearnHub/issues/46) | `[UI-04] Khung giao diện Chatbot AI trên mọi trang (lịch sử, trạng thái tải & lỗi)` | `REQ-UI-04` | P1 | `Week 3` |
| 7 | [#47](https://github.com/dongocphat007-ctrl/LearnHub/issues/47) | `[LEARN-06] Ghi chú theo mốc thời gian video (timestamp_seconds)` | `REQ-LEARN-06` | P2 | `Week 3` |
| 8 | [#48](https://github.com/dongocphat007-ctrl/LearnHub/issues/48) | `[GAMI-01][GAMI-02][GAMI-03] Gamification: XP, cấp độ, huy hiệu, streak/heatmap & bảng xếp hạng tuần` | `REQ-GAMI-01`–`03` | P2 | `Week 3` |
| 9 | [#49](https://github.com/dongocphat007-ctrl/LearnHub/issues/49) | `[GAMI-04] Chứng chỉ PDF kèm mã QR xác thực công khai (/certificates/verify/<mã>/)` | `REQ-GAMI-04` | P2 | `Week 3` |
| 10 | [#50](https://github.com/dongocphat007-ctrl/LearnHub/issues/50) | `[RADAR-03][RADAR-04][RADAR-05] Radar kiến thức: get_topic_mastery, biểu đồ Chart.js & AI gợi ý ôn tập` | `REQ-RADAR-03`–`05` | P2 | `Week 4` |
| 11 | [#51](https://github.com/dongocphat007-ctrl/LearnHub/issues/51) | `[LEARN-07][PAY-07] Kế hoạch học cá nhân nhắc lịch & hoàn tiền thông minh (<7 ngày, <20%)` | `REQ-LEARN-07`, `REQ-PAY-07` | P2 | `Week 4` |
| 12 | [#52](https://github.com/dongocphat007-ctrl/LearnHub/issues/52) | `[UI-05] Kiểm thử toàn hệ thống, bộ câu hỏi mẫu chatbot, báo cáo & kịch bản demo` | `REQ-UI-05` | P1 | `Week 4` |

## Ghi chú bàn giao & phụ thuộc chính
- **Bàn giao của Trang (theo DEC-006):** `learning.Enrollment`, `learning.LessonProgress`, `QuizAttempt`/`AttemptAnswer` (**30/12 — W2**); `get_progress_percent(user, course)` (**03/01 — W2**); `get_topic_mastery(user, course)` (**09/01 — W3**).
- **Phụ thuộc (theo DEC-006):** `courses.Course`/`Lesson`/`Quiz`/`Topic` (Nhi **31/12 — W2**), `ask_ai()` (**01/01 — W2**) & `/chatbot/ask/` (**06/01 — W3**), `create_notification()` (**03/01 — W2**), `refund_to_wallet(order)` (Hiếu **10/01 — W3**).
