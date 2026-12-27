# Kịch bản Demo Tuần 4 — Nguyễn Phan Minh Hiếu (`orders`, `payments`)

> **Phạm vi trình diễn:** Toàn bộ 16 REQ (`REQ-ORDER-01`–`07`, `REQ-PAY-01`–`06`, `REQ-PAY-08`–`10`) và 2 contract liên module (`get_effective_price`, `refund_to_wallet`) của phân hệ **Đơn hàng & Thanh toán**.  
> **Báo cáo chi tiết kèm bảng truy vết:** [`docs/02_quy_dinh_bao_cao/Bao_cao_module_Hieu.md`](../../02_quy_dinh_bao_cao/Bao_cao_module_Hieu.md)

---

## 1. Chuẩn bị môi trường trước giờ Demo (2 phút)

```powershell
# 1) Bật PostgreSQL 16 bằng Docker
docker compose up -d

# 2) Chạy migration và tạo dữ liệu demo (chạy lặp lại an toàn - idempotent)
python backend/manage.py migrate
python backend/manage.py seed_orders_payments_demo

# 3) Khởi động server local ở chế độ DEBUG=True (bật giả lập webhook REQ-PAY-04)
$env:DJANGO_DEBUG="true"
python backend/manage.py runserver 127.0.0.1:8000
```

> **Lưu ý mạng/offline:** Thư viện `Chart.js 4.4.1` đã được đóng gói sẵn trong `static/js/chart.umd.min.js` nên biểu đồ doanh thu chạy ổn định kể cả khi phòng demo không có mạng.

### Tài khoản Demo local *(chỉ dùng trên máy local, không dùng cho production)*
- **Quản trị viên (Admin):** `admin.demo@learnhub.vn` / `DemoPassword123!` *(đăng nhập tại `/admin/login/`)*
- **Học viên `.edu.vn`:** `sv.demo@hcmus.edu.vn` / `DemoPassword123!` *(có sẵn 1.500.000đ trong Ví LearnHub và 2 khóa trong giỏ)*
- **Bạn bè (nhận Referral & GiftCode):** `banbe.demo@gmail.com` / `DemoPassword123!`

---

## 2. Kịch bản Demo trực tiếp (5 phút — 6 bước)

### Bước 1 — Flash Sale, Combo & Giỏ hàng + Voucher + Học bổng `.edu.vn` (60 giây)
1. Mở `http://127.0.0.1:8000/orders/promotions/`:
   - Trình bày **Flash Sale** có đồng hồ đếm ngược trực tiếp (`Python Thực Chiến` giảm từ `600.000 VND` → `399.000 VND` qua hàm dùng chung `get_effective_price(course)`).
   - Trình bày **Combo Backend Fullstack (Python + Django)** giá `999.000 VND` (tiết kiệm `351.000 VND`).
2. Mở `http://127.0.0.1:8000/orders/cart/`:
   - Nhập mã `HETLUOT` → bị từ chối kèm thông báo hết lượt (`REQ-ORDER-03`).
   - Nhập mã `LEARNHUB20` → giảm 20% tối đa `150.000 VND` (trừ lượt bằng `transaction.atomic()` + `select_for_update()`), đồng thời cộng tự động **học bổng `.edu.vn`** (`REQ-ORDER-04`).
   - Bấm **"Đặt hàng ngay"** → sinh mã đơn chỉ chữ và số `LH...`, snapshot giá vào `OrderItem`, đặt hạn 30 phút (`REQ-ORDER-02`).

### Bước 2 — Thanh toán VietQR + Giả lập Webhook SePay (`DEBUG=True`) + Hóa đơn PDF (60 giây)
1. Mở trang thanh toán VietQR `http://127.0.0.1:8000/payments/orders/LHDEMO20270104/` (hoặc đơn vừa tạo):
   - Chỉ rõ mã VietQR, số tài khoản, số tiền chính xác và nội dung chuyển khoản là mã đơn `LH...` (`REQ-PAY-01`).
   - Bấm **"Giả lập chuyển khoản khớp tiền"** (hoặc chạy CLI `python backend/manage.py simulate_sepay_webhook --code LHDEMO20270104 --amount 359100`).
   - Nhấn mạnh: tính năng giả lập chỉ bật khi `DEBUG=True` (`DEBUG=False` trả HTTP 404 / `CommandError`) và đi qua đúng hàm `process_sepay_webhook()` của webhook thật (`REQ-PAY-02`, `REQ-PAY-04`).
2. Mở đơn đã thanh toán `http://127.0.0.1:8000/orders/LHDEMO20270101/` → bấm **"Tải hóa đơn PDF"** (`/payments/orders/LHDEMO20270101/invoice.pdf`) để tải và mở file PDF (`REQ-PAY-08`, chặn user khác HTTP 403, chặn đơn chưa `paid` HTTP 400).

### Bước 3 — Ví LearnHub: Nạp tiền `NAP...` & Thanh toán đơn bằng Ví (45 giây)
1. Mở `http://127.0.0.1:8000/payments/wallet/`:
   - Tạo lệnh nạp `200.000 VND` → sinh mã nạp `NAP...` + VietQR (`REQ-PAY-05`).
   - Bấm **"Giả lập webhook nạp ví (DEBUG)"** → cộng số dư đúng 1 lần (chống replay) và ghi `WalletTransaction`.
2. Trên đơn chờ thanh toán → bấm **"Thanh toán bằng Ví"** → trừ ví và hoàn tất đơn trong cùng `transaction.atomic()` + `select_for_update()`, đảm bảo số dư không bao giờ âm (`REQ-PAY-06`).

### Bước 4 — Admin Đối soát giao dịch lệch (45 giây)
1. Đăng nhập `admin.demo@learnhub.vn` tại `http://127.0.0.1:8000/admin/login/`, mở `http://127.0.0.1:8000/payments/reconciliation/`:
   - Trình bày giao dịch `LHDEMO20270103` bị chuyển thiếu (`600.000 VND` thực nhận `500.000 VND`) đang ở trạng thái **Cần đối soát**.
   - Nhập ghi chú → bấm **"Xác nhận thủ công"** hoặc **"Từ chối"** → ghi audit log vào `PaymentReconciliationLog` (`REQ-PAY-03`).

### Bước 5 — Admin Lịch sử giao dịch, Xuất Excel & Biểu đồ doanh thu Chart.js (45 giây)
1. Mở `http://127.0.0.1:8000/payments/admin/transactions/`:
   - Lọc theo trạng thái (`Thành công`) và phương thức (`SePay` / `Ví LearnHub`) → bấm **"Xuất Excel (.xlsx)"** để tải file khớp đúng bộ lọc (`REQ-PAY-09`).
2. Mở `http://127.0.0.1:8000/payments/admin/revenue/`:
   - Chuyển chế độ **Theo ngày / Theo tuần / Theo tháng** → chỉ rõ 3 thẻ KPI và biểu đồ cột hiển thị **Doanh thu thuần (xanh)** đã trừ **Hoàn tiền (đỏ — đơn `LHDEMO20270102`)** (`REQ-PAY-10`).

### Bước 6 — Giới thiệu bạn bè & Tặng khóa học `GiftCode` (45 giây)
1. Mở `http://127.0.0.1:8000/orders/referral/`: giới thiệu mã referral cá nhân, cơ chế thưởng cả 2 bên ở đơn thanh toán đầu tiên và chống tự giới thiệu/lạm dụng (`REQ-ORDER-06`).
2. Mở `http://127.0.0.1:8000/orders/gift/redeem/`: nhập mã `GIFTDEMO2027` → kích hoạt thành công 1 lần; thử nhập lại lần 2 bị chặn (`REQ-ORDER-07`).

---

## 3. Dàn ý 6 Slide bảo vệ phần `orders` & `payments`

1. **Slide 1 — Tổng quan phân hệ (16 REQ + 2 Contracts):** Kiến trúc 2 app `orders` (10 bảng) và `payments` (5 bảng) kết nối `courses`, `learning`, `notifications`.
2. **Slide 2 — An toàn dữ liệu & Giao dịch tài chính:** `NUMERIC(12,0)` cho VND, snapshot giá `OrderItem`, `transaction.atomic()` + `select_for_update()`, DB `CheckConstraint` (`used_count <= usage_limit`, `balance >= 0`, chống tự giới thiệu).
3. **Slide 3 — Thanh toán VietQR, SePay Webhook & Đối soát:** Xác thực `Authorization: Apikey`, chống replay `provider_transaction_id`, hàng đợi `needs_reconciliation` có log và giả lập `DEBUG=True`.
4. **Slide 4 — Khuyến mãi & Ví LearnHub:** `get_effective_price(course)` (Flash Sale/Combo), Voucher lock, học bổng `.edu.vn`, nạp `NAP...`, trả ví và contract `refund_to_wallet(order)` idempotent.
5. **Slide 5 — Báo cáo & Tính năng mở rộng:** Hóa đơn PDF (`reportlab`), xuất Excel (`openpyxl`), biểu đồ doanh thu thuần Chart.js (offline-safe), Referral & GiftCode.
6. **Slide 6 — Kết quả kiểm thử trên PostgreSQL 16:** **52/52 tests PASS** (0 failures, 0 errors), kèm kết quả kiểm tra trực tiếp 9/9 trang demo trên trình duyệt.
