# Tuần 02 LearnHub (Tuần 1/3 còn lại — Lõi P1 & Bàn giao Contract, Nhóm 4 người)

**Thời gian:** 28/12/2026–03/01/2027 *(lưu ý nghỉ Tết Dương lịch 01–03/01, ưu tiên bàn giao contract sớm trước 01/01)*
**Mục tiêu:** Hoàn thiện toàn bộ lõi P1 end-to-end từ Admin cấp user/đăng nhập → tạo & duyệt khóa → tìm kiếm `SearchVector` → mua hàng thanh toán QR/Webhook → học bài, làm quiz & đánh giá; onboarding **Giang Anh** (`DEC-008`) và **Phát** tiếp nhận hoàn thiện `orders`/`payments` Tuần 2 (`DEC-010`).

> **Quy ước bắt buộc `DEC-007` – `DEC-010` (tránh làm lộn & 0 xung đột migration):**
> - **Layout (`DEC-007`):** Chỉ lấy khung layout & design tokens từ bộ Quản lý văn bản cho **các trang riêng của LearnHub** (hỗ trợ Light/Dark mode & responsive), tuyệt đối không lấy nghiệp vụ/widget quản lý văn bản.
> - **Đối tượng & Cấp tài khoản (`DEC-007`, `DEC-009`):** Khóa tự đăng ký công khai (`/accounts/register/` trả `403`, chỉ Admin cấp tài khoản). **Học viên (`student`)** là **nhân viên công ty** (có Phòng ban, Chức vụ); **Giảng viên (`instructor`)** là **giảng viên thỉnh giảng** bên ngoài (có Bằng cấp, Trình độ, Chứng chỉ, chuyên môn, kinh nghiệm, tiểu sử — xem `docs/learnhub/architecture/erd-user.md`). Gắn mác rõ **`Video có sẵn`** (YouTube) và **`Học trực tiếp`** (Google Meet).
> - **Ownership migration (`DEC-008`, `DEC-010`):** Phát (`accounts`, `core`, `notifications`, `orders`, `payments`), Nhi (`courses`), Trang (`learning`), Giang Anh (`ui` không migration, `community`).

## Demo cuối tuần (03/01/2027)

Luồng E2E hoàn chỉnh trên PostgreSQL 16: Admin cấp tài khoản & đăng nhập/phân quyền 3 vai trò → Giảng viên thỉnh giảng tạo khóa & Admin duyệt → Học viên tìm kiếm bằng `SearchVector`, xem thử bài `is_preview`, thêm giỏ & thanh toán QR/Webhook cấp `Enrollment` → Vào học, đánh dấu hoàn thành, làm quiz & đánh giá/wishlist.

## Bàn giao contract bắt buộc trong Tuần 2

| Hạn chốt | Contract | Người cung cấp | Người dùng |
|---|---|---|---|
| **29/12/2026** | `role_required` + trang 403/404 + `base.html` Dark Mode & `DEC-009` | Phát | Cả nhóm |
| **30/12/2026** | Model `learning.Enrollment`, `LessonProgress`, `QuizAttempt`, `AttemptAnswer` + `grant_enrollment()` | Trang | Phát (`#12`, `#14`), Nhi (`#33`), Giang Anh (`#45`) |
| **31/12/2026** | Chốt `courses` models & `get_published_courses()` | Nhi | Giang Anh (`#42`), Phát (`#12`, `#5`) |
| **01/01/2027** | `core/ai_service.py::ask_ai(prompt, system=None)` (quota/cache/fallback) | Phát | Nhi (`#34`, `#36`), Trang (`#50`) |
| **03/01/2027** | Signal `payments.signals.order_paid`, `create_notification()`, `get_progress_percent(user, course)` | Phát & Trang | Cả nhóm |

## Danh sách 15 GitHub Issues của Tuần 2 (`Milestone: Week 2`)

| Owner | Issues | Mã REQ | Ưu tiên |
|---|---|---|---|
| **Đỗ Ngọc Phát** (`@dongocphat007-ctrl`) | • **Cụm Auth/Core/Noti** *(đã xong local)*: `#2` AUTH core (`role_required`, 403/404, khóa `/register/` 403); `#4` Hồ sơ `DEC-007` & Admin cấp/quản lý user; `#3` Google OAuth *(+ `ask_ai()`, `create_notification()`, khung `seed_demo`)*<br>• **Cụm Orders/Payments** *(tiếp quản `DEC-010`)*: `#12` Giỏ hàng (FK `courses.Course`); `#13` Đặt hàng, snapshot giá, mã `LH...`, hết hạn 30p; `#14` VietQR & Webhook SePay xác nhận tự động + `order_paid` | `REQ-AUTH-01`–`07`, `REQ-AI-01`, `REQ-NOTI-01`, `REQ-OPS-02`, `REQ-ORDER-01`–`02`, `REQ-PAY-01`–`02` | P1 (và P2 `#3`) |
| **Nguyễn Thị Yến Nhi** (`@nhi150807-blip`) | `#27` Tạo/sửa khóa học; `#28` Chương/bài/thứ tự/tài liệu; `#29` Gửi duyệt khóa; `#30` Admin duyệt/từ chối; `#33` Học thử `is_preview` & `get_published_courses()` | `REQ-COURSE-01`–`05` | P1 |
| **Huỳnh Thị Kim Trang** (`@tranghuynhitwork-prog`) | `#43` Tạo `learning` (`Enrollment`/`LessonProgress`), trang học bài & `get_progress_percent()`; `#44` Làm quiz tự động chấm + `QuizAttempt`/`AttemptAnswer` | `REQ-LEARN-01`–`03`, `REQ-RADAR-02` | P1 |
| **Giang Anh** *(thành viên bổ sung `DEC-008`)* | `#42` Tiếp nhận `ui`, nối `get_published_courses()` + `SearchVector` + responsive; `#45` Tạo app `community`: Đánh giá sao, bình luận & Wishlist | `REQ-UI-01`–`03`, `REQ-LEARN-04`–`05` | P1 |

## Phiếu nhiệm vụ chi tiết theo thành viên (Tuần 2 — 4 phiếu)

- **Đỗ Ngọc Phát:** [Nhiem_vu_Tuan2_Phat.md](./Nhiem_vu_Tuan2_Phat.md) — `#2`, `#4`, `#3` *(đã xong local)* + tiếp quản & hoàn thiện `#12`, `#13`, `#14` (`order_paid` **03/01**)
- **Nguyễn Thị Yến Nhi:** [Nhiem_vu_Tuan2_Nhi.md](./Nhiem_vu_Tuan2_Nhi.md) — `#27`, `#28`, `#29`, `#30`, `#33` + `get_published_courses()` (**31/12**)
- **Huỳnh Thị Kim Trang:** [Nhiem_vu_Tuan2_Trang.md](./Nhiem_vu_Tuan2_Trang.md) — `#43`, `#44` + `Enrollment`/`QuizAttempt` (**30/12**), `get_progress_percent()` (**03/01**)
- **Giang Anh:** [Nhiem_vu_Tuan2_GiangAnh.md](./Nhiem_vu_Tuan2_GiangAnh.md) — Onboarding (**28–29/12**) + `#42` UI/`SearchVector` (**31/12–01/01**) + `#45` app `community` Review & Wishlist (**02–03/01**)

## Gate cuối tuần

- PR vào `develop` bắt buộc có thành viên khác review (PR của Phát do Trang/Nhi/Giang Anh review), có bằng chứng test happy path + nhánh quyền/lỗi (403, ownership, idempotency webhook).
- Schema/migration chỉ do owner app sửa; không sửa migration đã merge.
- Mọi blocker kẹt quá 1 ngày phải báo nhóm trưởng ngay để hỗ trợ chéo (Phát ↔ Trang ↔ Nhi ↔ Giang Anh).
