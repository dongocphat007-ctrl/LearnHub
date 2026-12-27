# Nhiệm vụ Tuần 2 — Đỗ Ngọc Phát (Nhóm trưởng)

**Thời gian:** `28/12/2026 – 03/01/2027` *(Tuần 1/3 còn lại theo `DEC-006`)*  
**App phụ trách:** `accounts`, `core`, `notifications`, `ops`  
**Issues Tuần 2 (`Milestone: Week 2`):** [#2](https://github.com/dongocphat007-ctrl/LearnHub/issues/2), [#4](https://github.com/dongocphat007-ctrl/LearnHub/issues/4), [#3](https://github.com/dongocphat007-ctrl/LearnHub/issues/3) *(+ bàn giao contract `ask_ai()` và `create_notification()` sớm cho Tuần 3)*

## 1. Hạn bàn giao bắt buộc (Mở khóa cả nhóm)

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **28/12** | Merge [PR #32](https://github.com/dongocphat007-ctrl/LearnHub/pull/32) vào `main`, đóng `#11`/`#24`/`#26`, chốt `DEC-001` (SePay + VietQR) & `DEC-004` (Gemini/OpenAI cho `ask_ai`). | Cả nhóm |
| **29/12** | Decorator `role_required(...)` + trang lỗi `403.html` / `404.html` (`REQ-AUTH-04`) + đồng bộ role (`admin`, `instructor`, `student` hoặc xác nhận mapping với `staff`). | Nhi, Hiếu, Trang |
| **01/01** | `backend/core/ai_service.py::ask_ai(prompt, system=None)` có quota theo user/ngày, cache kết quả và fallback an toàn khi timeout/lỗi (`REQ-AI-01`). | Nhi (`#34`, `#36`), Trang (`#50`) |
| **03/01** | Bản đầu `notifications/services.py::create_notification(user, title, link)` (`REQ-NOTI-01`) + bản khung `python manage.py seed_demo` (`REQ-OPS-02`). | Nhi (`#30`, `#35`), Trang (`#45`, `#48`) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 28/12 — Thứ Ba 29/12 (`#2` — P1 ưu tiên số 1):**
  - Hoàn thiện `REQ-AUTH-01`–`04`: đăng nhập/đăng xuất (`/accounts/login/`, `/accounts/logout/`, thông báo lỗi chung không lộ email tồn tại, chặn tài khoản `is_active=False`, điều hướng theo vai trò), quên/đặt lại mật khẩu qua email có hạn **30 phút** dùng 1 lần, mật khẩu tối thiểu 8 ký tự.
  - Bàn giao `role_required` + `403.html` & `404.html`; cập nhật link `"Đăng nhập"` trong `base.html` trỏ sang `/accounts/login/` (phối hợp với Trang).
  - Mở PR `feature/accounts-auth-core` vào `develop` kèm unit tests cho login sai, user bị khóa, reset hết hạn/dùng lại và 403/404.
- **Thứ Tư 30/12 (`#4` — P1, áp dụng chặt `DEC-007`):**
  - Tạo migration `accounts.0003_+` chốt 3 vai trò chuẩn (`admin`, `instructor`, `student`) và 4 bảng hồ sơ theo `docs/learnhub/architecture/erd-user.md`:
    - `Department` + `Position` + `StudentProfile` cho **Học viên (nhân viên công ty: mã nhân viên, phòng ban, chức vụ, đơn vị/lớp)**.
    - `InstructorProfile` cho **Giảng viên thỉnh giảng (mã giảng viên, bằng cấp, trình độ, chứng chỉ, chuyên ngành, số năm kinh nghiệm, đơn vị công tác gốc, tiểu sử, portfolio, xác minh)**.
  - Triển khai `REQ-AUTH-06`–`07`: trang xem & sửa hồ sơ hiển thị đúng form theo vai trò (Học viên hiện phòng ban/chức vụ; Giảng viên hiện bằng cấp/trình độ/chứng chỉ/kinh nghiệm; avatar JPG/PNG `<= 2MB`, khóa sửa email/role) và trang Admin quản lý user/phòng ban/chức vụ/giảng viên thỉnh giảng (chặn Admin tự khóa/hạ quyền chính mình).
  - Mở PR `feature/accounts-profile-admin` vào `develop`.
- **Thứ Năm 31/12 — Thứ Sáu 01/01 (`REQ-AI-01` & `#3`):**
  - Dựng app `core` với `ask_ai(prompt, system=None)` (key lấy từ `.env`, timeout, quota/ngày, cache DB/Django cache, fallback không văng 500) để Nhi và Trang sẵn sàng dùng ngay đầu Tuần 3.
  - Cấu hình `django-allauth` cho Google OAuth (`#3` — `REQ-AUTH-05`, liên kết email trùng, chặn user `is_active=False`).
- **Thứ Bảy 02/01 — Chủ nhật 03/01 (Contract & Demo E2E Tuần 2):**
  - Tạo bản đầu `create_notification(user, title, link)` và lệnh `seed_demo` tạo user 3 vai trò + dữ liệu khóa/đơn mẫu (chạy lặp không tạo trùng).
  - Review PR của Hiếu, Nhi, Trang; chạy demo E2E cuối Tuần 2 và merge bản ổn định `develop` → `main` (`v0.2`).

## 3. Tiêu chí nghiệm thu (DoD)
- Mọi PR có đủ 9 mục theo `AGENTS.md`, `manage.py check` = 0 lỗi, `makemigrations --check --dry-run` sạch, có test happy path + test nhánh quyền/lỗi (403, user bị khóa, admin tự khóa, reset dùng lại, fallback `ask_ai`).
