# Báo cáo phần Module — Nguyễn Phan Minh Hiếu (`orders`, `payments`)

- **Thành viên phụ trách:** Nguyễn Phan Minh Hiếu (`@sidehieu03-collab`)
- **Module phụ trách:** `backend/orders`, `backend/payments`
- **Phạm vi REQ:** `REQ-ORDER-01` – `REQ-ORDER-07` (`EPIC-ORDER`), `REQ-PAY-01` – `REQ-PAY-06`, `REQ-PAY-08` – `REQ-PAY-10` (`EPIC-PAY`), và contract `refund_to_wallet(order)` hỗ trợ `REQ-PAY-07` (Huỳnh Thị Kim Trang)
- **Issues liên quan:** `#11`, `#12`, `#13`, `#14`, `#15`, `#16`, `#17`, `#18`, `#19`, `#20`, `#21`
- **Hạn nộp theo `DEC-006`:** 14/01/2027 (nộp cho Trang hợp nhất báo cáo đồ án)

---

## 1. Mục tiêu và phạm vi

### 1.1. Mục tiêu
Xây dựng hoàn chỉnh phân hệ thương mại điện tử và thanh toán của nền tảng học trực tuyến **LearnHub** trên kiến trúc **Django 6.1 + PostgreSQL 16**, đảm bảo toàn vẹn dữ liệu tài chính (transaction-safe, row-level locking, idempotency), phân quyền chặt chẽ phía backend và cung cấp đầy đủ contract tích hợp cho các phân hệ khác (`courses`, `learning`, `notifications`, `ui`).

### 1.2. Phạm vi yêu cầu (16 REQ trực tiếp + 1 contract liên module)

| Mức ưu tiên | Mã REQ | Mô tả ngắn gọn | Issue | Trạng thái |
|---|---|---|---|---|
| **Must / P1** | `REQ-ORDER-01` | Giỏ hàng: thêm, xóa, xóa sạch; chặn trùng & khóa đã sở hữu | `#12` | Hoàn thành |
| **Must / P1** | `REQ-ORDER-02` | Đặt hàng, snapshot giá, mã đơn `LH...`, hết hạn 30 phút, lịch sử đơn | `#13` | Hoàn thành |
| **Must / P1** | `REQ-ORDER-03` | Áp mã `Voucher` (%, giảm tối đa, hạn dùng, trừ lượt atomic lock) | `#15` | Hoàn thành |
| **Must / P1** | `REQ-ORDER-04` | Tự động giảm học bổng cho email `.edu.vn` theo trần cấu hình | `#15` | Hoàn thành |
| **Must / P1** | `REQ-PAY-01` | Trang thanh toán VietQR (QR, STK, số tiền, mã đơn, tự cập nhật trạng thái) | `#14` | Hoàn thành |
| **Must / P1** | `REQ-PAY-02` | Webhook SePay (API key header, dedupe, atomic lock, `raw_response`, `order_paid`) | `#14` | Hoàn thành |
| **Must / P1** | `REQ-PAY-03` | Đối soát giao dịch lệch (thiếu/thừa/sai nội dung) & Admin xác nhận/từ chối có log | `#16` | Hoàn thành |
| **Should / P2** | `REQ-ORDER-05` | Combo khóa học, Flash Sale có đếm ngược & hàm chung `get_effective_price(course)` | `#17` | Hoàn thành |
| **Should / P2** | `REQ-ORDER-06` | Giới thiệu bạn bè (Referral): mỗi user 1 mã, thưởng đơn đầu tiên, chống lạm dụng | `#19` | Hoàn thành |
| **Should / P2** | `REQ-PAY-04` | Giả lập webhook SePay cho demo (chỉ bật khi `DEBUG=True`, đi qua cùng hàm xử lý) | `#16` | Hoàn thành |
| **Should / P2** | `REQ-PAY-05` | Nạp tiền vào Ví LearnHub bằng chuyển khoản mã `NAP...` + `WalletTransaction` | `#18` | Hoàn thành |
| **Should / P2** | `REQ-PAY-06` | Thanh toán đơn bằng số dư Ví trong cùng transaction, số dư không bao giờ âm | `#18` | Hoàn thành |
| **Should / P2** | Contract `REQ-PAY-07` | Bàn giao `payments/services/wallet_service.py::refund_to_wallet(order)` idempotent | `#18` | Hoàn thành |
| **Should / P2** | `REQ-PAY-08` | Xuất hóa đơn PDF cho đơn đã thanh toán (chỉ chủ đơn & Admin) | `#20` | Hoàn thành |
| **Should / P2** | `REQ-PAY-09` | Admin lọc lịch sử giao dịch (trạng thái, SePay/Ví, ngày) & xuất Excel (`.xlsx`) | `#20` | Hoàn thành |
| **Should / P2** | `REQ-PAY-10` | Admin xem biểu đồ doanh thu Chart.js theo ngày/tuần/tháng (đã trừ hoàn tiền) | `#20` | Hoàn thành |
| **Could / P3** | `REQ-ORDER-07` | Tặng khóa học qua email bằng `GiftCode` dùng 1 lần, kích hoạt mới cấp `Enrollment` | `#21` | Hoàn thành |

---

## 2. Actor, quyền và điều kiện trước

Theo quyết định nhóm `DEC-007`, mô hình người dùng được phân biệt rõ ràng:
- **Học viên (`student`, nhân viên/cán bộ nội bộ công ty):** là chủ thể mua khóa học/combo, nạp và dùng Ví LearnHub, áp voucher, giới thiệu bạn bè, tải hóa đơn PDF đơn của mình, mua tặng và kích hoạt `GiftCode`.
- **Quản trị viên (`admin` / `is_staff` / `is_superuser`):** có quyền xem & xử lý hàng đợi đối soát (`/payments/reconciliation/`), xem chi tiết đơn và tải hóa đơn PDF hỗ trợ học viên, lọc lịch sử giao dịch & xuất Excel (`/payments/admin/transactions/`), xem biểu đồ doanh thu (`/payments/admin/revenue/`).
- **Hệ thống cổng thanh toán (SePay Webhook):** không dùng session người dùng; xác thực bắt buộc qua HTTP header `Authorization: Apikey <SEPAY_WEBHOOK_API_KEY>` so sánh hằng thời gian (`hmac.compare_digest`).

### Nguyên tắc cưỡng chế quyền phía backend
1. Mọi truy vấn giỏ hàng, đơn hàng, lịch sử đơn, polling trạng thái thanh toán, thanh toán ví và ví cá nhân đều lọc chặt theo `user=request.user`; truy cập tài nguyên người khác trả về **HTTP 403** (hóa đơn PDF, trang Admin) hoặc **HTTP 404** (chi tiết/thanh toán đơn).
2. Không có bất kỳ thao tác tiền, duyệt đối soát, đổi trạng thái đơn hay cấp quyền nào chỉ dựa vào ẩn nút giao diện.
3. Chức năng giả lập webhook (`REQ-PAY-04`) bị vô hiệu hóa hoàn toàn (HTTP 404 ở view và `CommandError` ở management command) khi `settings.DEBUG` là `False`.

---

## 3. Workflow (luồng chính và nhánh lỗi)

### 3.1. Luồng Giỏ hàng → Đặt hàng → Thanh toán QR / Ví → Cấp quyền (`REQ-ORDER-01..05`, `REQ-PAY-01..06`)

```mermaid
flowchart LR
    A[Học viên thêm khóa vào giỏ] --> B{Kiểm tra published, chưa sở hữu, chưa trùng}
    B -- Không hợp lệ --> B1[Trả lỗi rõ ràng]
    B -- Hợp lệ --> C[Tính giá qua get_effective_price + Voucher + .edu.vn]
    C --> D[Đặt hàng atomic: snapshot OrderItem, mã LH..., hạn 30p]
    D --> E{Chọn phương thức}
    E -- VietQR / SePay --> F[Hiển thị QR + Polling trạng thái]
    F --> G[SePay POST Webhook /api key check/]
    G --> H{Khớp mã, còn hạn, đúng tiền?}
    H -- Khớp --> I[Payment=succeeded, Order=paid, Enrollment, signal order_paid]
    H -- Thiếu/Thừa/Sai nội dung --> J[needs_reconciliation + Log cho Admin]
    E -- Ví LearnHub --> K[Lock Order + Wallet: trừ ví atomic, số dư >= 0]
    K --> I
    I --> L[Signal order_paid: thưởng Referral đơn đầu / kích hoạt GiftCode]
```

### 3.2. Các nhánh lỗi, ngoại lệ và bảo vệ dữ liệu trọng yếu
- **Race condition khi nhiều người dùng cùng áp 1 Voucher:** `consume_voucher()` khóa dòng bằng `Voucher.objects.select_for_update()` trong `transaction.atomic()`, cập nhật có điều kiện `used_count__lt=F("usage_limit")`, kết hợp ràng buộc CSDL `chk_voucher_used_lte_limit`.
- **Webhook replay (SePay gửi trùng):** kiểm tra trùng theo `provider_transaction_id` (unique trên cả `Payment` và `WalletTopUp`) và `WalletTransaction.idempotency_key` (`topup:<tx_id>`); gửi lặp trả HTTP 200 `{"status": "duplicate"}` mà không cộng tiền hoặc phát `order_paid` lần 2.
- **Đơn quá hạn 30 phút:** `expire_overdue_orders()` và `expire_order_if_overdue()` tự động chuyển `Order(pending)` có `expires_at < now` sang `expired` (và `Payment(pending)` sang `failed`), chặn thanh toán tiếp.
- **Số dư ví âm:** kiểm tra `wallet.balance >= order.total_amount` sau khi khóa `select_for_update()` trên `Wallet`, kết hợp DB `CheckConstraint(balance >= 0)`.
- **Hoàn tiền trùng (`refund_to_wallet`):** dùng `idempotency_key = f"refund:order:{order.pk}"` duy nhất trong bảng `WalletTransaction`; gọi lặp nhiều lần trả về bản ghi hoàn tiền cũ, tuyệt đối không cộng tiền lần 2.
- **Lạm dụng Referral (`REQ-ORDER-06`):** chặn tự giới thiệu (cả service và DB `CheckConstraint(~Q(referrer=F("referee")))`), `referee` là `OneToOneField` (mỗi người chỉ được giới thiệu 1 lần), chặn giới thiệu chéo, chặn người đã từng có đơn `paid`, giới hạn số lượt thưởng/người, và voucher thưởng gắn `assigned_user`.
- **Chưa kích hoạt GiftCode (`REQ-ORDER-07`):** `ensure_enrollments_for_order()` kiểm tra `order.gift_codes.exists()` để không cấp quyền học cho đơn tặng; chỉ khi người nhận đăng nhập và kích hoạt mã thành công trong `transaction.atomic()` + `select_for_update()` mới gọi `grant_course_enrollment()`.

---

## 4. Thiết kế dữ liệu, API và UI

### 4.1. Kiến trúc CSDL (15 bảng thuộc 2 app `orders` & `payments`)
Chi tiết sơ đồ ERD nền tảng được lưu tại `docs/learnhub/architecture/erd-order-payment.md`. Chuỗi migration sạch (không sửa `0001_initial`):
- **App `orders` (10 bảng):**
  - `0001_initial`: `Cart`, `CartItem`, `Voucher`, `Order`, `OrderItem`.
  - `0002_cartitem_orderitem_course_fk`: chuyển `CartItem.course` và `OrderItem.course` sang `ForeignKey("courses.Course", on_delete=models.PROTECT)` kèm `UniqueConstraint`.
  - `0003_voucher_assigned_user_referralcode_combo_flashsale_and_more`: thêm `Voucher.assigned_user`, `Combo`, `FlashSale`, `ReferralCode`, `Referral`.
  - `0004_giftcode`: thêm `GiftCode`.
- **App `payments` (5 bảng):**
  - `0001_initial`: `Payment`, `PaymentReconciliationLog`, `Wallet`, `WalletTopUp`, `WalletTransaction`.
  - `0002_alter_payment_order`: cho phép `Payment.order` nullable để lưu các giao dịch chuyển khoản sai nội dung (không khớp đơn nào) vào hàng đợi đối soát.

### 4.2. Các Contract liên module đã bàn giao
1. `orders/services/pricing_service.py::get_effective_price(course, *, at=None)` → trả về `Decimal` (giá Flash Sale đang chạy hoặc giá gốc), dùng chung cho `ui`, `courses`, `orders`.
2. `payments/signals.py::order_paid` → phát trong `transaction.on_commit(...)` với kwargs `(order, payment)` cho `learning`, `notifications`, `orders`.
3. `payments/services/wallet_service.py::refund_to_wallet(order, *, note="")` (re-export ở `payments.services.refund_to_wallet`) → hoàn tiền về Ví LearnHub an toàn, idempotent cho `REQ-PAY-07` của Trang.
4. `orders/services/enrollment_adapter.py` → `user_owns_course`, `ensure_enrollments_for_order`, `grant_course_enrollment` tự động nối với `learning.Enrollment` khi app `learning` được merge.

### 4.3. Danh sách Endpoint / URL chính

| App | URL Pattern | Phương thức | Quyền | Chức năng / REQ |
|---|---|---|---|---|
| `orders` | `/orders/cart/` | GET, POST | Học viên | Xem giỏ, áp/gỡ voucher, học bổng `.edu.vn`, đặt hàng (`REQ-ORDER-01..04`) |
| `orders` | `/orders/cart/add/<course_id>/`, `/remove/<course_id>/`, `/clear/` | POST | Học viên | Thêm/xóa/xóa sạch giỏ hàng (`REQ-ORDER-01`) |
| `orders` | `/orders/history/`, `/orders/<order_code>/` | GET | Chủ đơn / Admin | Lịch sử đơn (tự hết hạn 30p) & chi tiết đơn (`REQ-ORDER-02`) |
| `orders` | `/orders/promotions/`, `/orders/combos/<slug>/buy/` | GET, POST | Công khai / Học viên | Danh sách Combo & Flash Sale có đếm ngược, mua Combo (`REQ-ORDER-05`) |
| `orders` | `/orders/referral/` | GET, POST | Học viên | Mã giới thiệu cá nhân, nhập mã bạn bè, danh sách voucher thưởng (`REQ-ORDER-06`) |
| `orders` | `/orders/gift/`, `/orders/gift/redeem/` | GET, POST | Học viên | Mua tặng khóa học qua email & kích hoạt mã nhận quà (`REQ-ORDER-07`) |
| `payments` | `/payments/orders/<order_code>/`, `.../status/` | GET | Chủ đơn | Trang VietQR + API JSON polling trạng thái (`REQ-PAY-01`) |
| `payments` | `/payments/webhooks/sepay/` | POST | SePay API Key | Nhận webhook SePay tự động xác nhận đơn & nạp ví (`REQ-PAY-02`, `03`, `05`) |
| `payments` | `/payments/webhooks/sepay/simulate/` | POST | Login + `DEBUG=True` | Giả lập webhook demo đi qua cùng `process_sepay_webhook()` (`REQ-PAY-04`) |
| `payments` | `/payments/reconciliation/`, `.../<id>/action/` | GET, POST | Admin | Hàng đợi đối soát, xác nhận / từ chối thủ công có log (`REQ-PAY-03`) |
| `payments` | `/payments/wallet/`, `/payments/orders/<code >/pay-wallet/` | GET, POST | Học viên | Số dư ví, tạo mã nạp `NAP...`, lịch sử biến động, trả đơn bằng ví (`REQ-PAY-05`, `06`) |
| `payments` | `/payments/orders/<order_code>/invoice.pdf` | GET | Chủ đơn / Admin | Tải hóa đơn PDF cho đơn `paid` (`REQ-PAY-08`) |
| `payments` | `/payments/admin/transactions/`, `.../export/` | GET | Admin | Lọc lịch sử giao dịch & xuất Excel `.xlsx` (`REQ-PAY-09`) |
| `payments` | `/payments/admin/revenue/`, `.../data/` | GET | Admin | Biểu đồ doanh thu Chart.js & API tổng hợp đã trừ hoàn tiền (`REQ-PAY-10`) |

### 4.4. Giao diện người dùng (UI)
Toàn bộ 10 template dưới `backend/templates/orders/` và `backend/templates/payments/` đều kế thừa `base.html` chuẩn của LearnHub (tuân thủ `DEC-007`), có đủ trạng thái rỗng (empty state), thông báo lỗi/thành công rõ ràng và hiển thị responsive.

---

## 5. Triển khai và quyết định kỹ thuật

- **Công nghệ thực tế sử dụng:** Django 6.1, PostgreSQL 16 (`psycopg[binary]`), `python-dotenv`, `reportlab` (xuất PDF hóa đơn), `openpyxl` (xuất Excel `.xlsx`), Chart.js 4.4 (biểu đồ doanh thu phía client).
- **Kiến trúc Service Layer:** Tách toàn bộ nghiệp vụ ra `orders/services/` (`cart_service`, `order_service`, `pricing_service`, `voucher_service`, `referral_service`, `gift_service`, `enrollment_adapter`) và `payments/services/` (`webhook_service`, `reconciliation_service`, `wallet_service`, `invoice_service`, `report_service`); view chỉ xử lý HTTP, quyền và điều hướng.
- **Kiểu tiền tệ VND:** Toàn bộ cột tiền dùng `DecimalField(max_digits=12, decimal_places=0)` (`NUMERIC(12, 0)` trên PostgreSQL) để tránh sai số dấu phẩy động.
- **Khắc phục lỗi tương thích PostgreSQL 16 thực tế:** Khi chạy test trên PostgreSQL 16 (`learnhub-postgres`), phát hiện lỗi `FOR UPDATE cannot be applied to the nullable side of an outer join` ở `reconciliation_service.py` do `Payment.order` cho phép `NULL` kết hợp `.select_related("order")`. Đã xử lý bằng cách bỏ `.select_related("order")` khi khóa `Payment` và khóa `Order` riêng bằng `Order.objects.select_for_update()`.
- **Cấu hình môi trường (dùng placeholder, không lưu secret):**
  ```env
  SEPAY_BANK_NAME=MBBank
  SEPAY_ACCOUNT_NUMBER=0000000000
  SEPAY_ACCOUNT_NAME=LEARNHUB DEMO
  SEPAY_WEBHOOK_API_KEY=replace-with-your-sepay-api-key
  ```
- **Vai trò công cụ AI:** AI hỗ trợ sinh mã nguồn, kiểm thử và tài liệu theo đúng quy chuẩn `AGENTS.md`; mọi quyết định kiến trúc/phạm vi (`DEC-001`, `DEC-006`, `DEC-007`) và duyệt PR đều do thành viên nhóm chịu trách nhiệm.

---

## 6. Kiểm thử (bảng truy vết REQ và bằng chứng thực tế)

### 6.1. Môi trường kiểm thử
- **CSDL:** PostgreSQL 16 (`postgres:16-alpine` chạy qua Docker Compose, container `learnhub-postgres` cổng `127.0.0.1:55432`, test DB `test_learnhub`).
- **Lệnh kiểm tra đã chạy:**
  - `python backend/manage.py check` → `System check identified no issues (0 silenced).`
  - `python backend/manage.py makemigrations --check --dry-run` → `No changes detected`
  - `python backend/manage.py test orders payments accounts courses ui --noinput --verbosity 1` → **`Ran 52 tests in 139.816s — OK`** (0 failures, 0 errors).

### 6.2. Bảng truy vết `REQ → Module → Test Case → Kết quả`

| Mã REQ | Module / Service | Test Case chính (file) | Kỳ vọng (Expected) | Kết quả (Actual) |
|---|---|---|---|---|
| `REQ-ORDER-01` | `orders.services.cart_service` | `CartServiceAndViewsTests.test_add_duplicate_unpublished_owned_and_ownership_isolation` (`orders/tests.py`) | Chặn khóa nháp/đã sở hữu, không trùng item, user khác không xóa được giỏ, tổng tiền cập nhật ngay | **PASS** |
| `REQ-ORDER-02` | `orders.services.order_service` | `OrderCheckoutAndHistoryTests.test_checkout_snapshot_order_code_expiry_and_history_isolation` (`orders/tests.py`) | Mã `LHYYYYMMDDNNN`, giá snapshot bất biến, quá 30p tự `expired`, lịch sử tách theo user (404 người khác) | **PASS** |
| `REQ-ORDER-03` | `orders.services.voucher_service` | `VoucherAndEduScholarshipTests.test_voucher_respects_percent_and_max_cap`, `test_expired_and_exhausted_vouchers_are_rejected` (`orders/tests.py`) | Tính đúng % & trần giảm, từ chối mã hết hạn/hết lượt, không vượt `usage_limit` | **PASS** |
| `REQ-ORDER-04` | `orders.services.pricing_service` | `VoucherAndEduScholarshipTests.test_edu_scholarship_applies_only_to_edu_vn_with_cap`, `test_cart_view_apply_voucher_and_checkout` (`orders/tests.py`) | Chỉ `.edu.vn` được giảm theo trần cấu hình, email thường = 0 | **PASS** |
| `REQ-ORDER-05` | `orders.services.pricing_service` | `ComboAndFlashSaleTests.test_get_effective_price_uses_flash_sale_and_reverts_when_expired`, `test_combo_pricing_and_order_creation` (`orders/tests.py`) | `get_effective_price()` trả giá sale khi đang chạy và tự về giá gốc khi hết giờ; Combo tạo đơn đúng `combo_price` | **PASS** |
| `REQ-ORDER-06` | `orders.services.referral_service` | `ReferralTests.test_referral_rewards_both_users_once_on_first_paid_order`, `test_referral_blocks_self_referral_and_duplicate_abuse` (`orders/tests.py`) | Cả 2 nhận voucher đúng 1 lần ở đơn đầu tiên; chặn tự giới thiệu, lặp, chéo và người lạ dùng voucher | **PASS** |
| `REQ-ORDER-07` | `orders.services.gift_service` | `GiftCodeTests.test_gift_code_lifecycle_single_use_and_no_enrollment_before_redeem` (`orders/tests.py`) | Chưa kích hoạt = 0 Enrollment; sau thanh toán gửi mail chứa mã; kích hoạt 1 lần cấp Enrollment; dùng lần 2 bị chặn | **PASS** |
| `REQ-PAY-01` | `payments.views` | `VietQRAndSePayWebhookTests.test_vietqr_payment_page_and_status_polling_enforce_ownership` (`payments/tests.py`) | Chủ đơn thấy QR/STK/số tiền/mã đơn & JSON polling; người khác bị chặn 404 | **PASS** |
| `REQ-PAY-02` | `payments.services.webhook_service` | `VietQRAndSePayWebhookTests.test_real_sepay_webhook_marks_paid_grants_enrollment_and_deduplicates_replay`, `test_webhook_rejects_invalid_api_key` (`payments/tests.py`) | Sai API key → 401; khớp tiền → `paid` + `raw_response` + Enrollment + `order_paid` đúng 1 lần; replay bị dedupe | **PASS** |
| `REQ-PAY-03` | `payments.services.reconciliation_service` | `ReconciliationAndWebhookSimulatorTests.test_underpayment_overpayment_and_wrong_content_flag_reconciliation`, `test_admin_can_approve_and_reject_reconciliation_and_non_admin_is_blocked` (`payments/tests.py`) | Thiếu/thừa/sai nội dung vào `needs_reconciliation` + log; user thường 403; Admin duyệt/từ chối ghi log đầy đủ | **PASS** |
| `REQ-PAY-04` | `payments.views`, `simulate_sepay_webhook` | `ReconciliationAndWebhookSimulatorTests.test_simulator_is_blocked_when_debug_is_false`, `test_simulator_runs_same_webhook_service_when_debug_is_true` (`payments/tests.py`) | `DEBUG=False` trả 404 & `CommandError`; `DEBUG=True` gọi đúng `process_sepay_webhook()` | **PASS** |
| `REQ-PAY-05` | `payments.services.wallet_service` | `WalletAndRefundContractTests.test_wallet_topup_webhook_credits_once_and_deduplicates` (`payments/tests.py`) | Webhook mã `NAP...` cộng ví đúng 1 lần, ghi `WalletTransaction`; replay không cộng lần 2 | **PASS** |
| `REQ-PAY-06` & Contract `PAY-07` | `payments.services.wallet_service` | `WalletAndRefundContractTests.test_wallet_payment_prevents_negative_balance_and_enforces_ownership`, `test_refund_to_wallet_is_idempotent_and_rejects_unpaid_order` (`payments/tests.py`) | Thiếu tiền bị chặn (số dư không âm), sai chủ bị 403; `refund_to_wallet()` gọi lặp không cộng tiền lần 2 | **PASS** |
| `REQ-PAY-08` | `payments.services.invoice_service` | `InvoiceExcelRevenueTests.test_invoice_pdf_permissions_and_paid_only_guard` (`payments/tests.py`) | Người khác 403, đơn chưa `paid` 400; chủ đơn & Admin tải file `%PDF-` hợp lệ | **PASS** |
| `REQ-PAY-09` | `payments.services.report_service` | `InvoiceExcelRevenueTests.test_admin_transactions_excel_export_matches_filters_and_blocks_non_admin` (`payments/tests.py`) | User thường 403; file `.xlsx` parse bằng `openpyxl` khớp đúng bộ lọc `status` & `method` | **PASS** |
| `REQ-PAY-10` | `payments.services.report_service` | `InvoiceExcelRevenueTests.test_admin_revenue_chart_subtracts_refunded_orders_and_blocks_non_admin` (`payments/tests.py`) | User thường 403; doanh thu theo `day`/`week`/`month` trừ đúng đơn `refunded` (`650k - 200k = 450k`) | **PASS** |

---

## 7. Kết quả, giới hạn và phần cần phối hợp tích hợp

### 7.1. Kết quả đạt được
- Hoàn thành **16/16 REQ** được giao (`REQ-ORDER-01..07`, `REQ-PAY-01..06`, `REQ-PAY-08..10`) và **2 contract liên module** (`get_effective_price`, `refund_to_wallet`), đạt **52/52 tests PASS** (gồm 33 tests thuộc `orders`/`payments` và 19 tests regression của `accounts`/`courses`/`ui`) trên PostgreSQL 16.

### 7.2. Giới hạn thực tế & phần phụ thuộc nhóm
1. **Tích hợp `learning.Enrollment` (Trang):** App `learning` chưa được merge vào `develop` tại thời điểm hoàn thiện báo cáo; phân hệ `orders`/`payments` đã tích hợp sẵn lớp `enrollment_adapter.py` có thể tự động nối vào `learning.Enrollment` ngay khi Trang merge mà không cần sửa code, và đã được kiểm chứng bằng test hook.
2. **Tích hợp `notifications` (Phát):** Email tặng khóa học (`REQ-ORDER-07`) hiện gửi best-effort qua Django `send_mail`; khi app `notifications` của Phát hoàn thiện có thể gắn thêm listener cho `order_paid`.
3. **Môi trường SePay thực tế (`DEC-001`):** Môi trường phát triển và demo dự phòng dùng giả lập webhook (`DEBUG=True`); để nhận webhook chuyển khoản ngân hàng thật cần cấu hình tài khoản SePay + public HTTPS URL (ngrok/Cloudflare Tunnel) và điền biến môi trường thật vào `.env` (không commit vào Git).
4. **Font tiếng Việt có dấu trong PDF (`REQ-PAY-08`):** Để đảm bảo không phụ thuộc file font hệ điều hành khi triển khai đa nền tảng, hóa đơn PDF hiện chuyển tự sang chữ không dấu gọn gàng trên font Helvetica chuẩn của ReportLab; có thể nhúng thêm font TrueType Unicode (ví dụ `DejaVuSans.ttf`) ở giai đoạn tối ưu giao diện sau.

---

## 8. PR và commit liên quan

| Tuần | PR GitHub | Nhánh | Commit | Nội dung chính |
|---|---|---|---|---|
| **Tuần 1** | PR `#22` (đã merge vào `develop`) | `feature/orders-week1-foundation` | `e89e5da` | ERD, khung models `orders`/`payments` (`0001_initial`), admin, signal `order_paid`, khảo sát sandbox (`DEC-001`), 9 unit tests |
| **Tuần 2** | PR `#62` (`https://github.com/dongocphat007-ctrl/LearnHub/pull/62`) | `feature/orders-payments-week2` → `develop` | `0dcc72f` | `#12`, `#13`, `#14`: FK `courses.Course` (`orders.0002`), `cart_service`, `order_service`, lịch sử đơn, trang VietQR + polling, webhook SePay |
| **Tuần 3** | PR `#63` (`https://github.com/dongocphat007-ctrl/LearnHub/pull/63`) | `feature/orders-payments-week3` → `feature/orders-payments-week2` | `1335896` | `#15`–`#19`: Voucher atomic lock, `.edu.vn`, đối soát Admin, giả lập webhook `DEBUG=True`, Combo/FlashSale + `get_effective_price`, Ví LearnHub + `refund_to_wallet`, Referral |
| **Tuần 4** | PR `#64` (`https://github.com/dongocphat007-ctrl/LearnHub/pull/64`) | `feature/orders-payments-week4` → `feature/orders-payments-week3` | `940ebc3` | `#20`, `#21`: Hóa đơn PDF (`reportlab`), lịch sử giao dịch xuất Excel (`openpyxl`), biểu đồ doanh thu Chart.js, GiftCode (`orders.0004`) |
