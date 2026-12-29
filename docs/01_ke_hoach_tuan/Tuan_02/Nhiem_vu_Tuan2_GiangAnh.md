# Nhiệm vụ Tuần 2 — Giang Anh *(Thành viên bổ sung theo `DEC-008`)*

**Thời gian:** `28/12/2026 – 03/01/2027` *(Tuần 1/3 còn lại theo `DEC-006`, `DEC-008`, `DEC-009`, `DEC-010`)*  
**App phụ trách:** `ui` *(tiếp nhận từ Trang, không có migration)*, `community` *(app mới cho Đánh giá, Wishlist & Q&A)*  
**Issues Tuần 2 (`Milestone: Week 2`):** [#42](https://github.com/dongocphat007-ctrl/LearnHub/issues/42), [#45](https://github.com/dongocphat007-ctrl/LearnHub/issues/45)

## 1. Hạn bàn giao bắt buộc trong Tuần 2

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **29/12** | Hoàn tất onboarding môi trường (clone repo, Docker PostgreSQL 16, `migrate`, `test` xanh), gửi tài khoản GitHub cho Phát thêm vào repo/`CODEOWNERS` và nắm vững `AGENTS.md` + `DEC-007` + `DEC-009`. | Phát (Nhóm trưởng) |
| **01/01** | Giao diện công khai `ui` nối dữ liệu thật `get_published_courses()` của Nhi, tìm kiếm `SearchVector`, lọc danh mục/giá/hình thức học (`Video có sẵn` YouTube / `Học trực tiếp` Google Meet theo `DEC-009`). | Cả nhóm (Demo E2E Tuần 2) |
| **03/01** | App `backend/community/` (`CourseReview`, `Wishlist` + migration `community.0001_initial`), đánh giá 1–5 sao & Wishlist hoàn chỉnh. | Nhi (`courses`), Trang (`learning`), cả nhóm |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 28/12 — Thứ Ba 29/12 (Onboarding & làm quen codebase):**
  - Clone repo `LearnHub`, chuyển sang nhánh `develop`, chạy `docker compose up -d db`, `python backend/manage.py migrate` và `manage.py test` trên PostgreSQL 16.
  - Đọc kỹ `AGENTS.md`, `docs/04_quy_trinh_nhom/DECISIONS_CAN_CHOT.md` (`DEC-006`–`DEC-010`) và `docs/learnhub/architecture/erd-user.md`.
  - **Bắt buộc nắm `DEC-007` & `DEC-009` để không làm lộn:**
    - Chỉ kế thừa khung layout & design tokens từ bộ Quản lý văn bản (`src/styles/global.css`, `tailwind.config.js`, `static/css/learnhub.css`) cho **các trang riêng của LearnHub** — tuyệt đối không đưa menu/widget quản lý văn bản vào LearnHub.
    - **Học viên (`student`)** = nhân viên trong công ty (`StudentProfile`: Phòng ban, Chức vụ); **Giảng viên (`instructor`)** = giảng viên thỉnh giảng (`InstructorProfile`: Bằng cấp, Trình độ, Chứng chỉ, Chuyên ngành, Kinh nghiệm, Tiểu sử).
    - Giữ nguyên badge **`Video có sẵn`** (YouTube) và **`Học trực tiếp`** (Google Meet); trang công khai không mở tự đăng ký (`/accounts/register/` đã khóa 403).
- **Thứ Tư 30/12 — Thứ Sáu 01/01 (`#42` — `REQ-UI-01`, `REQ-UI-02`, `REQ-UI-03`, P1 ưu tiên số 1):**
  - Đồng bộ với `base.html` mới của Phát (đã có AppSidebar/AppHeader, Dark Mode, link `/accounts/login/`, `/accounts/logout/`, `/accounts/profile/` và chuông `unread_notifications_count`).
  - Sau khi Nhi bàn giao `get_published_courses()` (**31/12**): nối `backend/ui/views.py` vào dữ liệu thật từ `courses.Course`.
  - Trang chi tiết khóa học hiển thị đúng hồ sơ **Giảng viên thỉnh giảng** từ `InstructorProfile` (bằng cấp, trình độ, chứng chỉ, số năm kinh nghiệm, tiểu sử), KHÔNG gắn phòng ban/chức vụ công ty.
  - Cài tìm kiếm full-text PostgreSQL (`SearchVector('title', 'short_description', 'description')`), lọc danh mục/khoảng giá/hình thức học, phân trang, trạng thái rỗng/lỗi thân thiện và responsive 2 kích thước (desktop + mobile).
  - Mở PR `feature/ui-real-courses-search` vào `develop` kèm unit tests cho `SearchVector`, lọc, phân trang và dữ liệu rỗng.
- **Thứ Bảy 02/01 — Chủ nhật 03/01 (`#45` — `REQ-LEARN-04`, `REQ-LEARN-05`):**
  - Tạo app mới `backend/community/` (chỉ Giang Anh tạo migration cho `community`, không sửa migration của `learning` hay `courses`).
  - Định nghĩa `CourseReview` (`UniqueConstraint(user, course)`, rating 1–5, bình luận) và `Wishlist` (`UniqueConstraint(user, course)`), tạo `community.0001_initial`, đăng ký Admin.
  - Nghiệp vụ Đánh giá: kiểm tra ở backend chỉ học viên đã có `learning.Enrollment` (Trang bàn giao `30/12`) mới được đánh giá (người chưa mua trả 403), mỗi người 1 đánh giá/khóa (được sửa), cập nhật điểm trung bình ngay và gọi `create_notification()` của Phát báo giảng viên.
  - Nghiệp vụ Wishlist: toggle thêm/bỏ bằng 1 thao tác, trang yêu thích chỉ hiện khóa của `request.user`, tự gắn nhãn «đã sở hữu» nếu đã có `Enrollment`.
  - Mở PR `feature/community-reviews-wishlist` vào `develop` kèm unit tests đầy đủ.

## 3. Tiêu chí nghiệm thu (DoD)
- Mọi PR có đủ 9 mục theo `AGENTS.md`, `manage.py check` = 0 lỗi, `makemigrations --check --dry-run` sạch.
- Test đầy đủ: `SearchVector` trên PostgreSQL 16, chặn user chưa mua đánh giá (403), sửa lại đánh giá cũ, Wishlist không lộ khóa của user khác, kiểm tra responsive desktop + mobile.
