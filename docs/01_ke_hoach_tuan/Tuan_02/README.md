# Tuần 02 LearnHub (Tuần 1/3 còn lại — Lõi P1 & Bàn giao Contract)

**Thời gian:** 28/12/2026–03/01/2027 *(lưu ý nghỉ Tết Dương lịch 01–03/01, ưu tiên bàn giao contract sớm trước 01/01)*
**Mục tiêu:** Hoàn thiện toàn bộ lõi P1 end-to-end từ đăng ký/đăng nhập → tạo & duyệt khóa → tìm kiếm → mua hàng thanh toán QR/Webhook → học bài, làm quiz & đánh giá.

## Demo cuối tuần (03/01/2027)

Luồng E2E hoàn chỉnh trên PostgreSQL 16: Đăng ký/đăng nhập/phân quyền → Giảng viên tạo khóa & Admin duyệt → Học viên tìm kiếm bằng `SearchVector`, xem thử bài `is_preview`, thêm giỏ & thanh toán QR/Webhook cấp `Enrollment` → Vào học, đánh dấu hoàn thành, làm quiz & đánh giá.

## Bàn giao contract bắt buộc trong Tuần 2

| Hạn chốt | Contract | Người cung cấp | Người dùng |
|---|---|---|---|
| **29/12/2026** | `role_required` + trang 403/404 | Phát | Cả nhóm |
| **30/12/2026** | Model `learning.Enrollment`, `LessonProgress`, `QuizAttempt`, `AttemptAnswer` | Trang | Hiếu, Nhi |
| **31/12/2026** | Chốt `courses` models & `get_published_courses()` | Nhi | Hiếu, Trang, Phát |
| **01/01/2027** | `core/ai_service.py::ask_ai(prompt, system=None)` (quota/cache/fallback) | Phát | Nhi, Trang |
| **03/01/2027** | Signal `payments.signals.order_paid` | Hiếu | Phát, Nhi, Trang |
| **03/01/2027** | `get_progress_percent(user, course)` & `create_notification()` bản đầu | Trang & Phát | Cả nhóm |

## Danh sách 15 GitHub Issues của Tuần 2 (`Milestone: Week 2`)

| Owner | Issues | Mã REQ | Ưu tiên |
|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | `#2` AUTH core (đăng ký, login/logout, reset 30p, `role_required`, 403/404); `#4` Hồ sơ & Admin quản lý user; `#3` Google OAuth *(+ chuẩn bị `ask_ai()` & `create_notification()` sớm)* | `REQ-AUTH-01`–`07`, `REQ-AI-01` | P1 (và P2 `#3`) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | `#27` Tạo/sửa khóa học; `#28` Chương/bài/thứ tự/tài liệu; `#29` Gửi duyệt khóa; `#30` Admin duyệt/từ chối; `#33` Học thử `is_preview` & `get_published_courses()` | `REQ-COURSE-01`–`05` | P1 |
| **Nguyễn Phan Minh Hiếu** (`@sidehieu03-collab`) | `#12` Giỏ hàng (chuyển FK `courses.Course`); `#13` Đặt hàng, snapshot giá, mã `LH...`, hết hạn 30p; `#14` VietQR & Webhook SePay xác nhận tự động + `order_paid` | `REQ-ORDER-01`–`02`, `REQ-PAY-01`–`02` | P1 |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | `#43` Model `Enrollment`/`LessonProgress`, trang học bài & `get_progress_percent()`; `#42` Nối dữ liệu thật `Course` + `SearchVector` + responsive; `#44` Làm quiz + `QuizAttempt`/`AttemptAnswer`; `#45` Đánh giá sao, bình luận & Wishlist | `REQ-LEARN-01`–`05`, `REQ-RADAR-02`, `REQ-UI-01`–`03` | P1 |

## Gate cuối tuần

- PR nhỏ theo từng issue vào `develop`, review bởi thành viên khác, có bằng chứng test happy path + nhánh quyền/lỗi (403, ownership, idempotency webhook).
- Schema/migration chỉ do owner app sửa; không sửa migration đã merge.
- Mọi blocker kẹt quá 1 ngày phải báo nhóm trưởng ngay để hỗ trợ chéo (Phát↔Trang, Nhi↔Hiếu).
