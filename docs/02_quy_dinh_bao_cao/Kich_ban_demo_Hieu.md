# Kịch bản Demo & Dàn ý Slide — Phân hệ `orders` & `payments` (Nguyễn Phan Minh Hiếu)

## 1. Chuẩn bị môi trường trước giờ Demo (2 phút)

```powershell
# 1) Bật PostgreSQL 16 bằng Docker
docker compose up -d

# 2) Chạy migration và tạo dữ liệu demo (chạy lặp lại an toàn)
python backend/manage.py migrate
python backend/manage.py seed_orders_payments_demo

# 3) Khởi động server ở chế độ DEBUG=True (bật nút giả lập webhook demo REQ-PAY-04)
$env:DJANGO_DEBUG="true"
python backend/manage.py runserver
```

### Tài khoản Demo (chỉ dùng local, không dùng cho production)
- **Học viên `.edu.vn`:** `sv.demo@hcmus.edu.vn` / `DemoPassword123!` *(có sẵn 1.500.000đ trong Ví LearnHub và 2 khóa trong giỏ)*
- **Bạn bè (nhận Referral & GiftCode):** `banbe.demo@gmail.com` / `DemoPassword123!`
- **Quản trị viên (Admin):** `admin.demo@learnhub.vn` / `DemoPassword123!`

---

## 2. Kịch bản Demo trực tiếp (5 phút, 6 bước trọn bộ)

### Bước 1 — Combo, Flash Sale & Giỏ hàng + Voucher + Học bổng `.edu.vn` (60 giây)
1. Mở `http://127.0.0.1:8000/orders/promotions/`:
   - Cho thấy **Flash Sale** có đồng hồ đếm ngược tự động (`Python Thực Chiến` giảm từ 600.000đ → 399.000đ qua `get_effective_price(course)`) và **Combo Backend Fullstack** tiết kiệm 351.000đ.
2. Đăng nhập `sv.demo@hcmus.edu.vn` và mở `http://127.0.0.1:8000/orders/cart/`:
   - Nhập mã `HETLUOT` → hệ thống từ chối kèm thông báo hết lượt.
   - Nhập mã `LEARNHUB20` → giảm 20% (tối đa 150.000đ) **cộng thêm tự động học bổng `.edu.vn`**.
   - Bấm **"Đặt hàng ngay"** → sinh mã đơn chữ và số `LH...`, snapshot giá vào `OrderItem`, chuyển thẳng sang trang thanh toán VietQR.

### Bước 2 — Thanh toán VietQR + Giả lập Webhook SePay (`DEBUG=True`) + Tải Hóa đơn PDF (60 giây)
1. Trên trang `/payments/orders/<mã_đơn>/`:
   - Cho thấy mã **VietQR**, thông tin ngân hàng, số tiền chính xác và nội dung chuyển khoản là mã đơn `LH...`.
   - Bấm **"Giả lập chuyển khoản khớp tiền"** (hoặc chạy CLI `python backend/manage.py simulate_sepay_webhook --code LHDEMO20270104 --amount 359100`).
   - Giải thích: nút/lệnh này chỉ bật khi `DEBUG=True` (`DEBUG=False` trả 404/`CommandError`) và gọi đúng hàm `process_sepay_webhook()` của webhook thật.
2. Đơn tự chuyển sang **Đã thanh toán** → bấm **"Tải hóa đơn PDF"** (`/payments/orders/LHDEMO20270101/invoice.pdf`) mở file PDF chuẩn ngay trên trình duyệt.

### Bước 3 — Ví LearnHub: Nạp tiền `NAP...` & Thanh toán đơn bằng Ví (45 giây)
1. Mở `http://127.0.0.1:8000/payments/wallet/`:
   - Tạo lệnh nạp 200.000đ → sinh mã `NAP...` + VietQR.
   - Bấm **"Giả lập webhook nạp ví (DEBUG)"** → số dư cộng đúng 1 lần và ghi vào bảng `WalletTransaction`.
2. Mở đơn chờ thanh toán `/payments/orders/LHDEMO20270104/` → bấm **"Thanh toán bằng Ví"** → trừ ví và hoàn tất đơn trong cùng `transaction.atomic()` (số dư không bao giờ âm).

### Bước 4 — Admin Đối soát giao dịch lệch (45 giây)
1. Đăng nhập `admin.demo@learnhub.vn`, mở `http://127.0.0.1:8000/payments/reconciliation/`:
   - Cho thấy giao dịch `LHDEMO20270103` bị chuyển thiếu (cần 600.000đ, thực nhận 500.000đ) ở trạng thái `Cần đối soát`.
   - Nhập ghi chú đối soát → bấm **"Xác nhận thủ công"** (hoặc **"Từ chối"**) → ghi nhận tức thì vào bảng `PaymentReconciliationLog`.

### Bước 5 — Admin Lịch sử giao dịch, Xuất Excel & Biểu đồ doanh thu Chart.js (45 giây)
1. Mở `http://127.0.0.1:8000/payments/admin/transactions/`:
   - Lọc theo `Trạng thái = Thành công` / `Phương thức = SePay` → bấm **"Xuất Excel (.xlsx)"** tải về file Excel khớp đúng bộ lọc.
2. Mở `http://127.0.0.1:8000/payments/admin/revenue/`:
   - Chuyển qua lại `Theo ngày` / `Theo tuần` / `Theo tháng` → chỉ rõ **Doanh thu thuần** đã trừ đơn hoàn tiền `LHDEMO20270102` (450.000đ).

### Bước 6 — Giới thiệu bạn bè & Tặng khóa học `GiftCode` (45 giây)
1. Mở `http://127.0.0.1:8000/orders/referral/` xem mã giới thiệu cá nhân.
2. Đăng nhập `banbe.demo@gmail.com` → mở `http://127.0.0.1:8000/orders/gift/redeem/` → nhập mã `GIFTDEMO2027` → kích hoạt thành công lần 1; thử nhập lại `GIFTDEMO2027` lần 2 → hệ thống chặn vì mã chỉ dùng 1 lần.

---

## 3. Dàn ý 6 Slide trình bày phần `orders` & `payments`

1. **Slide 1 — Tổng quan phân hệ & Phạm vi (16 REQ + 2 Contracts):** Sơ đồ nối 2 app `orders` (10 bảng) và `payments` (5 bảng) với `courses`, `learning`, `notifications`.
2. **Slide 2 — Thiết kế dữ liệu & An toàn giao dịch:** Snapshot giá `OrderItem`, `NUMERIC(12,0)` cho VND, `transaction.atomic()` + `select_for_update()`, DB `CheckConstraint` (`used_count <= usage_limit`, `balance >= 0`, chống tự giới thiệu).
3. **Slide 3 — Luồng Thanh toán VietQR, Webhook SePay & Đối soát:** Sơ đồ luồng xác thực `Authorization: Apikey`, dedupe `provider_transaction_id`, tách nhánh `needs_reconciliation` + log Admin và giả lập `DEBUG=True`.
4. **Slide 4 — Khuyến mãi thông minh & Ví LearnHub:** `get_effective_price(course)` (Flash Sale/Combo), Voucher lock, học bổng `.edu.vn`, nạp ví `NAP...`, trả ví và contract `refund_to_wallet(order)` idempotent.
5. **Slide 5 — Báo cáo & Tiện ích mở rộng:** Hóa đơn PDF (`reportlab`), xuất Excel (`openpyxl`), biểu đồ doanh thu thuần Chart.js (đã trừ hoàn tiền), Referral & GiftCode.
6. **Slide 6 — Kết quả kiểm thử trên PostgreSQL 16:** **52/52 tests PASS** (0 failures, 0 errors), bao gồm phân quyền 403/404, `DEBUG=False` chặn simulator, chống race condition và replay idempotency.
