# Nhiệm vụ Tuần 2 — Đỗ Ngọc Phát (Nhóm trưởng)

**Thời gian:** `28/12/2026 – 03/01/2027` *(Tuần 1/3 còn lại theo `DEC-006`, `DEC-008`, `DEC-009`, `DEC-010`)*  
**App phụ trách:** `accounts`, `core`, `notifications`, `ops` **+ `orders`, `payments`** *(tiếp quản từ Hiếu ngày `29/12` theo `DEC-010`)*  
**Issues Tuần 2 (`Milestone: Week 2`):** [#2](https://github.com/dongocphat007-ctrl/LearnHub/issues/2), [#4](https://github.com/dongocphat007-ctrl/LearnHub/issues/4), [#3](https://github.com/dongocphat007-ctrl/LearnHub/issues/3), [#12](https://github.com/dongocphat007-ctrl/LearnHub/issues/12), [#13](https://github.com/dongocphat007-ctrl/LearnHub/issues/13), [#14](https://github.com/dongocphat007-ctrl/LearnHub/issues/14)

## 1. Hạn bàn giao bắt buộc (Mở khóa cả nhóm)

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **29/12** *(Đã xong local)* | Chốt `DEC-001` (`SEPAY_*` trong `settings.py`/`.env.example`), `DEC-008`–`DEC-010`; bàn giao `role_required(...)`, `403.html`/`404.html`, khóa `/accounts/register/` (403), Admin cấp user (`DEC-009`), `base.html` Dark Mode (`DEC-007`), `ask_ai()`, `create_notification()`, khung `seed_demo`. | Nhi, Trang, Giang Anh |
| **30/12 – 31/12** | Kế thừa nhánh Tuần 2 `orders`: migration `orders.0002_*` chuyển `CartItem.course` & `OrderItem.course` sang `ForeignKey("courses.Course", on_delete=models.PROTECT)` + giỏ hàng & đặt hàng an toàn concurrency (`#12`, `#13`). | Nhi, Trang, Giang Anh |
| **03/01** | Hoàn thiện VietQR & Webhook SePay xác nhận tự động, cấp `Enrollment` (kích hoạt lại nếu `is_active=False`) và phát signal `payments.signals.order_paid` idempotent (`#14`). | Giang Anh (`#37`), Trang (`#43`), Nhi |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 28/12 — Thứ Ba 29/12 (Hoàn tất cụm `accounts`/`core`/`notifications` & Chuyển giao `DEC-010`):**
  - Đã hoàn thành trên nhánh `feature/accounts-auth-profile-admin`: `#2` Auth core + `role_required` + 403/404, `#4` `Department`/`Position`/`StudentProfile`/`InstructorProfile` (`DEC-007`) + khóa tự đăng ký công khai & Admin cấp tài khoản (`DEC-009`), `#3` Google OAuth chỉ liên kết tài khoản đã cấp, `ask_ai()`, `create_notification()` và khung `seed_demo`.
  - Khai báo biến cấu hình `SEPAY_BANK_NAME`, `SEPAY_ACCOUNT_NUMBER`, `SEPAY_ACCOUNT_NAME`, `SEPAY_WEBHOOK_API_KEY`, `EDU_SCHOLARSHIP_DISCOUNT_PERCENT`, `EDU_SCHOLARSHIP_MAX_DISCOUNT` vào `backend/config/settings.py` và `.env.example` theo `DEC-001`.
  - Push & merge nhánh nền Tuần 2 vào `develop`; gán lại Issues `#12`–`#21` về `@dongocphat007-ctrl` và thêm Giang Anh vào repo.
- **Thứ Tư 30/12 — Thứ Năm 31/12 (Tiếp quản & sửa `#12`, `#13` từ nhánh `PR #62`):**
  - Tạo nhánh mới từ `develop` (ví dụ `feature/orders-payments-week2-phat`), cherry-pick/kế thừa code Tuần 2 từ nhánh `origin/feature/orders-payments-week2`.
  - **Sửa dứt điểm các lỗi đã audit ở phần `orders`:**
    1. Chặn Open Redirect (`url_has_allowed_host_and_scheme`) cho tham số `next` trong `cart_add_view` và `cart_remove_view`.
    2. Khóa `Cart.objects.select_for_update()` trong `create_order_from_cart()` chống double-click tạo 2 đơn; bọc retry/lock cho `generate_order_code()` chống `IntegrityError`.
    3. Sửa `enrollment_adapter.py`: khi học viên mua lại khóa từng bị hoàn tiền (`Enrollment.is_active == False`), bật lại `is_active = True`.
    4. Xử lý rõ đơn `0 VND` (`total_amount == 0`).
- **Thứ Sáu 01/01 — Chủ nhật 03/01 (Hoàn thiện `#14`, đồng bộ UI `DEC-007` & Demo E2E Tuần 2):**
  - **Sửa dứt điểm các lỗi phần `payments` & UI của Tuần 2:**
    1. Siết regex `ORDER_CODE_PATTERN` sang `r"\b(LH\d{8}[A-Za-z0-9]{3,})\b"`; bọc `IntegrityError` cho `provider_transaction_id` trong `process_sepay_webhook()` để 2 webhook đồng thời vẫn trả `200 duplicate`; bọc lock khi tạo `Payment(pending)` ở `order_payment_view()`.
    2. Đồng bộ 4 template (`cart.html`, `order_detail.html`, `order_history.html`, `order_payment.html`) theo design tokens của `base.html` mới (xóa khối `{% if messages %}` bị lặp, hỗ trợ Dark Mode, responsive 1 cột trên mobile).
    3. Bổ sung unit tests còn thiếu (checkout giỏ rỗng, chưa login, webhook bắn vào đơn `EXPIRED` → `needs_reconciliation`).
  - Mở PR vào `develop`, nhờ **Trang** hoặc **Nhi** review/approve, đóng PR `#62` cũ của Hiếu; tổng duyệt demo E2E Tuần 2 và release `v0.2`.

## 3. Tiêu chí nghiệm thu (DoD)
- Mọi PR có đủ 9 mục theo `AGENTS.md`, reviewer độc lập (Trang/Nhi/Giang Anh) approve, `manage.py check` = 0 lỗi, `makemigrations --check --dry-run` sạch, pass 100% tests trên PostgreSQL 16.
