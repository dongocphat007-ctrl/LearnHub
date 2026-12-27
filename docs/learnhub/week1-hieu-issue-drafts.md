# Draft GitHub Issues — Nguyễn Phan Minh Hiếu (`orders`, `payments`)


> **Đồng bộ lịch rút gọn (DEC-006 — 27/12/2026):** Toàn bộ 11 issues (`#11`–`#21`) đã gắn Milestone trên GitHub: `Week 1` (`#11`), `Week 2` (`#12`–`#14`), `Week 3` (`#15`–`#19`), `Week 4` (`#20`–`#21`).
Các issue dưới đây bao phủ toàn bộ phạm vi phụ trách của **Nguyễn Phan Minh Hiếu** (`EPIC-ORDER`: `REQ-ORDER-01`–`07`; `EPIC-PAY`: `REQ-PAY-01`–`06`, `08`–`10`, cùng đầu mối contract `refund_to_wallet(order)` cho `REQ-PAY-07` của Trang), tuân thủ mẫu bắt buộc trong `AGENTS.md`.

> **Trạng thái đăng GitHub:** Đã tạo đầy đủ **11 issues (`#11`–`#21`)** trên `dongocphat007-ctrl/LearnHub` và gán cho `@sidehieu03-collab`.

## Bảng tổng hợp

| # | GitHub Issue | Tiêu đề | REQ | Ưu tiên | Tuần | Trạng thái |
|---|---|---|---|---|---|---|
| 1 | [#11](https://github.com/dongocphat007-ctrl/LearnHub/issues/11) | Khởi tạo Project, ERD Cart/Order/Payment, khung model & khảo sát sandbox | Foundation / `DEC-001` | P1 | `Week 1` | Đang thực hiện |
| 2 | [#12](https://github.com/dongocphat007-ctrl/LearnHub/issues/12) | Giỏ hàng: thêm, xóa, cập nhật và chặn trùng/đã sở hữu | `REQ-ORDER-01` | P1 | `Week 2` | Open |
| 3 | [#13](https://github.com/dongocphat007-ctrl/LearnHub/issues/13) | Đặt hàng, snapshot giá, mã đơn `LH...`, hết hạn 30 phút & lịch sử đơn | `REQ-ORDER-02` | P1 | `Week 2` | Open |
| 4 | [#14](https://github.com/dongocphat007-ctrl/LearnHub/issues/14) | Thanh toán chuyển khoản VietQR & Webhook SePay xác nhận tự động | `REQ-PAY-01`, `REQ-PAY-02` | P1 | `Week 2` | Open |
| 5 | [#15](https://github.com/dongocphat007-ctrl/LearnHub/issues/15) | Mã giảm giá (Voucher) atomic lock & học bổng email `.edu.vn` | `REQ-ORDER-03`, `REQ-ORDER-04` | P1 | `Week 3` | Open |
| 6 | [#16](https://github.com/dongocphat007-ctrl/LearnHub/issues/16) | Đối soát giao dịch lệch (`needs_reconciliation`) & giả lập webhook `DEBUG=True` | `REQ-PAY-03`, `REQ-PAY-04` | P1/P2 | `Week 3` | Open |
| 7 | [#17](https://github.com/dongocphat007-ctrl/LearnHub/issues/17) | Combo khóa học, Flash Sale & hàm tính giá chung `get_effective_price(course)` | `REQ-ORDER-05` | P2 | `Week 3` | Open |
| 8 | [#18](https://github.com/dongocphat007-ctrl/LearnHub/issues/18) | Ví LearnHub: nạp tiền `NAP...`, thanh toán bằng ví & `refund_to_wallet(order)` | `REQ-PAY-05`, `REQ-PAY-06` (+ contract `PAY-07`) | P2 | `Week 3` | Open |
| 9 | [#19](https://github.com/dongocphat007-ctrl/LearnHub/issues/19) | Giới thiệu bạn bè nhận voucher (Referral) | `REQ-ORDER-06` | P2 | `Week 3` | Open |
| 10 | [#20](https://github.com/dongocphat007-ctrl/LearnHub/issues/20) | Hóa đơn PDF, lịch sử giao dịch xuất Excel & biểu đồ doanh thu | `REQ-PAY-08`, `REQ-PAY-09`, `REQ-PAY-10` | P2 | `Week 4` | Open |
| 11 | [#21](https://github.com/dongocphat007-ctrl/LearnHub/issues/21) | Tặng khóa học cho bạn qua email (Gift Code) | `REQ-ORDER-07` | P3 | `Week 4` | Open |

---

## Issue 1 — `[T1][Foundation] GitHub Project, ERD Cart/Order/Payment, khung model Django & khảo sát sandbox thanh toán`

- **Labels:** `module:orders`, `module:payments`, `priority:P1`, `type:docs`, `type:feature`
- **Milestone:** `Week 1`

```text
REQ / issue: Tuần 1 — Phân công Hiếu (Foundation cho EPIC-ORDER, EPIC-PAY & DEC-001)
Actor và mục tiêu: Nhóm phát triển cần GitHub Project, danh sách issue, ERD Cart/Order/Payment, khung model Django ban đầu và tài liệu khảo sát sandbox thanh toán để thống nhất kiến trúc trước khi code nghiệp vụ ở T2–T5.
Điều kiện trước / quyền: Repo LearnHub đã có khung Django + accounts.User (Phát T1). Chỉ Hiếu tạo migration cho orders và payments.
Luồng chính (đánh số bước):
1. Chuẩn bị thiết kế GitHub Project (v2), Labels, Milestones và toàn bộ issue cho phạm vi Hiếu.
2. Dựng ERD chi tiết cho Cart, CartItem, Voucher, Order, OrderItem, Payment, PaymentReconciliationLog, Wallet, WalletTopUp, WalletTransaction.
3. Tạo app Django `orders` và `payments` với khung model, constraints, admin và migration ban đầu; chưa FK cứng sang `courses.Course` vì Nhi bàn giao `courses` vào cuối T2.
4. Khảo sát SePay + VietQR, VNPay Sandbox và MoMo Sandbox; đề xuất phương án chốt `DEC-001`.
Nhánh lỗi / ngoại lệ / timeout:
- App `courses` chưa tồn tại ở T1 → dùng `course_id` (`BigIntegerField`) tạm thời và ghi rõ kế hoạch chuyển sang FK ở T2 sau khi `courses` merge.
- Chưa chốt `DEC-001` → không tích hợp credential/provider thật ở T1.
Dữ liệu đọc/ghi, API/event và ownership:
- Sở hữu Hiếu: `backend/orders/`, `backend/payments/`, `docs/learnhub/architecture/erd-order-payment.md`, `docs/learnhub/architecture/payment-sandbox-research.md`, `docs/learnhub/github-project-setup.md`, `docs/learnhub/week1-hieu-issue-drafts.md`.
- Đọc/tham chiếu: `accounts.User` (Phát), `courses.Course` (dependency Nhi cuối T2).
Acceptance:
- Có tài liệu thiết lập GitHub Project và đầy đủ issue draft theo mẫu AGENTS.md.
- Có ERD Mermaid cho Cart, Order, Payment, Wallet và đối soát.
- `python backend/manage.py check` đạt không lỗi; migration ban đầu của `orders` và `payments` tạo thành công; unit test model pass.
- Có tài liệu so sánh sandbox thanh toán để nhóm chốt `DEC-001`.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Phát | Dependency: `accounts.User` (Phát T1), `courses.Course` (Nhi cuối T2).
Bằng chứng kiểm tra: Kết quả `manage.py check`, `makemigrations`, và unit test model trên nhánh `feature/orders-week1-foundation`.
```

---

## Issue 2 — `[ORDER-01] Quản lý giỏ hàng (thêm, xóa, cập nhật)`

- **Labels:** `module:orders`, `priority:P1`, `type:feature`
- **Milestone:** `Week 2` (T2–T4)

```text
REQ / issue: REQ-ORDER-01 (EPIC-ORDER)
Actor và mục tiêu: Là Học viên, tôi muốn thêm, xóa và cập nhật giỏ hàng để chọn khóa muốn mua.
Điều kiện trước / quyền: User đã đăng nhập; mọi thao tác chỉ tác động lên giỏ hàng của chính `request.user`. Khóa học phải ở trạng thái published (từ app `courses`).
Luồng chính (đánh số bước):
1. Học viên bấm thêm khóa học vào giỏ (hoặc xóa item khỏi giỏ).
2. Backend kiểm tra xác thực và ownership của Cart.
3. Kiểm tra khóa học tồn tại, đang published, chưa nằm trong `Enrollment` của user và chưa có trong `CartItem`.
4. Thêm/xóa `CartItem` qua `orders/services/cart_service.py`.
5. Tính lại tổng tiền giỏ hàng qua hàm tính giá chung và trả về trạng thái giỏ mới nhất.
Nhánh lỗi / ngoại lệ / timeout:
- Chưa đăng nhập → 401/redirect trang đăng nhập.
- Khóa học đã sở hữu (`Enrollment` tồn tại) → từ chối kèm thông báo tiếng Việt rõ ràng.
- Thêm trùng khóa đã có trong giỏ → không tạo bản ghi trùng (unique constraint `(cart, course)`), báo trạng thái hợp lệ.
- Khóa học không tồn tại hoặc chưa publish → 404/400.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `orders.Cart`, `orders.CartItem`.
- Đọc: `courses.Course` (Nhi), `learning.Enrollment` (Trang).
Acceptance:
- Chặn thêm khóa đã sở hữu.
- Không thêm trùng một khóa hai lần (cả ở service lẫn DB constraint).
- Tổng tiền cập nhật ngay khi thay đổi giỏ.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Phát hoặc Trang | Dependency: `courses.Course` (Nhi cuối T2), `learning.Enrollment` (Trang cuối T2).
Bằng chứng kiểm tra: Unit/integration test happy path, test chặn khóa đã sở hữu, test chặn thêm trùng, test user khác không sửa được giỏ của nhau.
```

---

## Issue 3 — `[ORDER-02] Đặt hàng, snapshot giá, mã đơn LH... và lịch sử đơn`

- **Labels:** `module:orders`, `priority:P1`, `type:feature`
- **Milestone:** `Week 3` (T2–T4)

```text
REQ / issue: REQ-ORDER-02 (EPIC-ORDER)
Actor và mục tiêu: Là Học viên, tôi muốn đặt hàng từ giỏ và xem lại lịch sử đơn của mình.
Điều kiện trước / quyền: User đã đăng nhập, giỏ hàng không rỗng, không chứa khóa đã sở hữu. Lịch sử và chi tiết đơn chỉ trả về đơn thuộc `request.user` (trừ Admin).
Luồng chính (đánh số bước):
1. Học viên xác nhận đặt hàng từ giỏ hiện tại.
2. Trong `transaction.atomic()`, backend kiểm tra lại các khóa trong giỏ (chưa sở hữu, đang published) và tính giá tại thời điểm mua.
3. Sinh mã đơn duy nhất dạng `LHYYYYMMDDNNN` (chỉ gồm chữ và số, ví dụ `LH20261219001`).
4. Tạo `Order` (`status=pending`, `expires_at = now + 30 phút`) và các `OrderItem` lưu `course_title_snapshot`, `original_price_snapshot`, `unit_price_snapshot`.
5. Xóa các item đã đặt khỏi `Cart` và chuyển học viên tới trang thanh toán.
6. Khi học viên mở lịch sử đơn, lọc đúng `Order.objects.filter(user=request.user)` và tự động đánh dấu `expired` các đơn `pending` quá 30 phút.
Nhánh lỗi / ngoại lệ / timeout:
- Giỏ hàng rỗng → báo lỗi, không tạo đơn.
- Giá khóa thay đổi sau khi đặt → `OrderItem` giữ nguyên snapshot tại thời điểm mua.
- Đơn chưa thanh toán quá 30 phút → tự chuyển sang `expired`, không cho thanh toán tiếp.
- Truy cập chi tiết đơn của user khác → trả 403/404.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `orders.Order`, `orders.OrderItem`, xóa `orders.CartItem`.
- Đọc: `courses.Course` (Nhi), `learning.Enrollment` (Trang).
Acceptance:
- Đơn lưu giá tại thời điểm mua (snapshot không đổi khi giá khóa thay đổi sau đó).
- Mã đơn dạng `LH20261219001` chỉ gồm chữ và số.
- Đơn chưa thanh toán sau 30 phút tự hết hạn.
- Lịch sử chỉ hiện đơn của chính mình.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Phát | Dependency: `REQ-ORDER-01`, `courses.Course` (Nhi).
Bằng chứng kiểm tra: Test tạo đơn & kiểm tra regex mã đơn, test snapshot giá, test hết hạn sau 30 phút, test phân quyền lịch sử đơn.
```

---

## Issue 4 — `[PAY-01][PAY-02] Thanh toán chuyển khoản QR & Webhook SePay tự động xác nhận`

- **Labels:** `module:payments`, `priority:P1`, `type:feature`, `needs-decision`
- **Milestone:** `Week 4` (T4–T5)

```text
REQ / issue: REQ-PAY-01, REQ-PAY-02 (EPIC-PAY) | Liên quan: DEC-001
Actor và mục tiêu:
- Học viên muốn thanh toán đơn bằng chuyển khoản ngân hàng quét mã QR và thấy trạng thái tự cập nhật.
- Hệ thống cần nhận webhook từ SePay để tự xác nhận đơn đã thanh toán, tạo Enrollment và phát signal `order_paid`.
Điều kiện trước / quyền:
- Nhóm đã chốt `DEC-001` (SePay + VietQR).
- Trang thanh toán chỉ mở cho chủ đơn khi `order.status == pending` và chưa hết hạn.
- Endpoint webhook không dùng session user mà xác thực bằng header `Authorization: Apikey <SEPAY_WEBHOOK_API_KEY>` (từ biến môi trường).
Luồng chính (đánh số bước):
1. Học viên vào trang thanh toán đơn → backend tạo/lấy `Payment` (`pending`), sinh URL mã VietQR với STK, số tiền đúng `order.total_amount`, nội dung chuyển khoản là `order.order_code` (chỉ chữ và số).
2. Frontend polling nhẹ trạng thái đơn (`pending` → `paid` / `expired` / `needs_reconciliation`).
3. Khi ngân hàng báo có, SePay POST webhook JSON tới endpoint backend.
4. Backend kiểm tra API Key trong header (so sánh hằng thời gian `hmac.compare_digest`).
5. Mở `transaction.atomic()`, kiểm tra trùng `provider_transaction_id` (idempotency — nếu đã xử lý trả `{"success": true}` ngay).
6. Tách `order_code` từ nội dung chuyển khoản, khóa dòng `Order` và `Payment` bằng `select_for_update()`.
7. Lưu `Payment.raw_response`; nếu khớp mã đơn, đơn còn `pending` và `transferAmount == order.total_amount`:
   - Cập nhật `Payment.status = succeeded`, `Order.status = paid`, `paid_at = now`.
   - Gọi dịch vụ tạo `Enrollment` (contract với Trang) và bắn signal `order_paid`.
   - Trả HTTP 200 `{"success": true}`.
Nhánh lỗi / ngoại lệ / timeout:
- Sai hoặc thiếu API Key trong header → trả HTTP 401/403, không ghi nhận thanh toán.
- Webhook gửi lặp (replay cùng `provider_transaction_id`) → bỏ qua an toàn, không tạo Enrollment trùng, không bắn `order_paid` lần 2.
- Chuyển thiếu, chuyển thừa, đơn đã hết hạn hoặc không khớp mã đơn → không tự xác nhận; ghi `Payment` trạng thái `needs_reconciliation` kèm `raw_response` (chuyển sang `REQ-PAY-03`).
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `payments.Payment`, `orders.Order`.
- Signal phát ra (Hiếu bàn giao T5): `order_paid(sender, order, payment)` cho `learning` (Trang) và `notifications` (Phát).
Acceptance:
- Trang thanh toán hiện QR, STK, số tiền, nội dung là mã đơn chỉ chữ và số; tự cập nhật trạng thái.
- Sai API key bị từ chối; không xử lý trùng mã giao dịch SePay; chạy trong `transaction.atomic()` + `select_for_update()`.
- Thành công thì cập nhật `Payment`, tạo `Enrollment`, bắn `order_paid`, lưu `Payment.raw_response`.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Phát | Dependency: `DEC-001`, `REQ-ORDER-02`, contract `Enrollment` (Trang) và `notifications` (Phát).
Bằng chứng kiểm tra: Test sai API key (401/403), test webhook hợp lệ (paid + Enrollment + signal), test replay idempotency, test chuyển thiếu/thừa → `needs_reconciliation`.
```

---

## Issue 5 — `[ORDER-03][ORDER-04] Mã giảm giá (Voucher) & Học bổng email .edu.vn`

- **Labels:** `module:orders`, `priority:P1`, `type:feature`
- **Milestone:** `Week 5`

```text
REQ / issue: REQ-ORDER-03, REQ-ORDER-04 (EPIC-ORDER)
Actor và mục tiêu:
- Học viên nhập mã voucher để được giảm giá theo phần trăm, mức giảm tối đa, hạn dùng và số lượt.
- Sinh viên có email kết thúc bằng `.edu.vn` được cộng thêm mức giảm học bổng theo cấu hình.
Điều kiện trước / quyền: User đã đăng nhập và đang xem giỏ hàng/checkout của chính mình.
Luồng chính (đánh số bước):
1. Học viên nhập mã voucher khi checkout.
2. Service kiểm tra mã tồn tại, `is_active=True`, trong khoảng `valid_from <= now <= valid_until`, và `used_count < usage_limit`.
3. Kiểm tra email của `request.user` có kết thúc bằng `.edu.vn` (case-insensitive) để áp mức giảm học bổng (có trần giảm tối đa cấu hình trong settings/DB).
4. Khi tạo `Order`, trong `transaction.atomic()`, khóa bản ghi `Voucher` bằng `select_for_update()`, kiểm tra lại `used_count < usage_limit`, tăng `used_count` bằng `F("used_count") + 1` và lưu snapshot giảm giá lên `Order`.
Nhánh lỗi / ngoại lệ / timeout:
- Mã không tồn tại, hết hạn hoặc hết lượt → từ chối kèm lý do cụ thể bằng tiếng Việt.
- Nhiều request đồng thời dùng lượt cuối cùng của voucher → `select_for_update()` đảm bảo chỉ 1 đơn thành công, đơn còn lại báo hết lượt.
- Email không kết thúc bằng `.edu.vn` → không áp giảm học bổng.
- Tổng giảm vượt giá trị đơn → giới hạn `total_amount >= 0`.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `orders.Voucher`, `orders.Order`.
- Đọc: `accounts.User.email` (Phát).
Acceptance:
- Voucher kiểm tra đủ %, mức giảm tối đa, hạn dùng, số lượt; báo rõ lý do khi từ chối.
- Trừ lượt trong `transaction.atomic()` + `select_for_update()` chống vượt lượt khi đồng thời.
- Email `.edu.vn` được cộng giảm học bổng đúng cấu hình; email khác không được áp dụng.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Phát | Dependency: `REQ-ORDER-02`, `accounts.User`.
Bằng chứng kiểm tra: Test voucher hợp lệ/hết hạn/hết lượt, test concurrency/lock `select_for_update`, test `.edu.vn` vs `@gmail.com`.
```

---

## Issue 6 — `[PAY-03][PAY-04] Đối soát giao dịch lệch & Giả lập webhook (DEBUG=True)`

- **Labels:** `module:payments`, `priority:P1`, `type:feature`
- **Milestone:** `Week 5`

```text
REQ / issue: REQ-PAY-03, REQ-PAY-04 (EPIC-PAY)
Actor và mục tiêu:
- Admin xem và xử lý (xác nhận hoặc từ chối thủ công) các giao dịch lệch (`needs_reconciliation`) có ghi log đầy đủ.
- Nhóm phát triển giả lập webhook khi demo mà không phụ thuộc ngân hàng thật, chỉ hoạt động khi `DEBUG=True`.
Điều kiện trước / quyền:
- Đối soát: chỉ user có role `admin` (backend cưỡng chế, không chỉ ẩn UI).
- Giả lập webhook: chỉ bật khi `settings.DEBUG is True`; khi `DEBUG=False` trả 404/403.
Luồng chính (đánh số bước):
1. Admin mở danh sách `Payment` trạng thái `needs_reconciliation`, xem `raw_response`, số tiền nhận, nội dung chuyển khoản và đơn liên quan.
2. Admin chọn "Xác nhận thủ công" hoặc "Từ chối" kèm ghi chú bắt buộc.
3. Trong `transaction.atomic()` + `select_for_update()`, cập nhật trạng thái `Payment`/`Order`, tạo `PaymentReconciliationLog` ghi rõ `actor`, `action`, `previous_status`, `new_status`, `note`; nếu xác nhận thì cấp Enrollment và bắn `order_paid`.
4. Với `REQ-PAY-04`: management command `simulate_sepay_webhook` hoặc endpoint dev-only (khi `DEBUG=True`) tạo payload chuẩn SePay và gọi đúng hàm service xử lý webhook thật.
Nhánh lỗi / ngoại lệ / timeout:
- User không phải `admin` truy cập trang/endpoint đối soát → trả 403.
- Gọi giả lập webhook khi `DEBUG=False` → từ chối tuyệt đối (404/403).
- Admin xác nhận lại giao dịch đã xử lý xong → chặn chuyển trạng thái không hợp lệ.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `payments.Payment`, `payments.PaymentReconciliationLog`, `orders.Order`.
Acceptance:
- Chuyển thiếu/thừa/sai nội dung vào `needs_reconciliation`; Admin xem, xác nhận/từ chối và mọi thao tác được ghi log.
- Giả lập webhook chỉ chạy khi `DEBUG=True`, tắt khi `DEBUG=False`, dùng chung hàm xử lý với webhook thật.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Phát | Dependency: `REQ-PAY-02`, `role_required` (Phát T2).
Bằng chứng kiểm tra: Test quyền non-admin (403), test approve/reject ghi `PaymentReconciliationLog`, test giả lập webhook với `DEBUG=True` và `DEBUG=False`.
```

---

## Issue 7 — `[ORDER-05] Combo khóa học, Flash Sale & get_effective_price(course)`

- **Labels:** `module:orders`, `priority:P2`, `type:feature`
- **Milestone:** `Week 6` (T5–T6)

```text
REQ / issue: REQ-ORDER-05 (EPIC-ORDER)
Actor và mục tiêu: Là Học viên, tôi muốn mua combo nhiều khóa giá ưu đãi và săn flash sale có đồng hồ đếm ngược.
Điều kiện trước / quyền: Admin cấu hình Combo/FlashSale; mọi nơi hiển thị/tính giá gọi chung `get_effective_price(course)`.
Luồng chính (đánh số bước):
1. Thiết kế model `Combo`, `ComboItem`, `FlashSale` (có `starts_at`, `ends_at`, `sale_price`).
2. Triển khai service `get_effective_price(course)` làm nguồn chân lý duy nhất cho giỏ hàng, đơn hàng và hiển thị khóa học.
3. Hết thời gian `ends_at`, `get_effective_price(course)` tự động trả về giá gốc.
4. Học viên thêm combo vào giỏ hoặc mua khóa đang flash sale.
Nhánh lỗi / ngoại lệ / timeout:
- Flash sale hết hạn ngay lúc bấm đặt hàng → checkout tính lại theo giá gốc và thông báo rõ cho học viên trước khi xác nhận.
- Combo chứa khóa học viên đã sở hữu → xử lý/chặn theo rule thống nhất.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `orders.Combo`, `orders.FlashSale`.
- Contract chia sẻ: `get_effective_price(course)` cho UI/Courses (Trang, Nhi).
Acceptance:
- Combo nhiều khóa có giá ưu đãi; flash sale có thời gian bắt đầu/kết thúc và hết giờ tự về giá gốc.
- Mọi nơi tính giá gọi `get_effective_price(course)`.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Nhi | Dependency: `courses.Course` (Nhi), `REQ-ORDER-01/02`.
Bằng chứng kiểm tra: Test `get_effective_price` trước/trong/sau khung giờ flash sale; test đặt combo.
```

---

## Issue 8 — `[PAY-05][PAY-06] Ví LearnHub (Nạp tiền, Thanh toán ví & refund_to_wallet)`

- **Labels:** `module:payments`, `priority:P2`, `type:feature`
- **Milestone:** `Week 7` (T6–T7)

```text
REQ / issue: REQ-PAY-05, REQ-PAY-06 (và contract `refund_to_wallet(order)` cho `REQ-PAY-07` của Trang)
Actor và mục tiêu:
- Học viên nạp tiền vào ví LearnHub qua chuyển khoản (`NAP` + mã nạp) và dùng số dư ví thanh toán đơn hàng nhanh.
- Cung cấp hàm `refund_to_wallet(order)` an toàn giao dịch để module `learning` (Trang) gọi khi hoàn tiền hợp lệ.
Điều kiện trước / quyền: User đã đăng nhập; mọi thao tác ví chỉ trên `Wallet` của chính user (trừ webhook nạp tiền và hoàn tiền hệ thống).
Luồng chính (đánh số bước):
1. Nạp tiền (`REQ-PAY-05`): tạo `WalletTopUp` với `topup_code` dạng `NAP...` → hiển thị QR chuyển khoản → webhook SePay khớp `NAP...` và số tiền → trong `transaction.atomic()` + `select_for_update()` trên `Wallet`, cộng số dư và ghi `WalletTransaction` (idempotent theo `provider_transaction_id`).
2. Thanh toán bằng ví (`REQ-PAY-06`): trong `transaction.atomic()`, khóa `Wallet` và `Order` bằng `select_for_update()`; kiểm tra `wallet.balance >= order.total_amount`; trừ ví, ghi `WalletTransaction`, tạo `Payment(method=wallet, status=succeeded)`, cập nhật `Order(paid)`, tạo Enrollment và bắn `order_paid`.
3. Hoàn tiền (`refund_to_wallet(order)`): bàn giao contract trước 14/02 cho Trang; trong `transaction.atomic()` + `select_for_update()`, kiểm tra đơn chưa từng hoàn (`idempotency_key`), cộng lại số tiền vào ví và ghi `WalletTransaction(type=refund)`.
Nhánh lỗi / ngoại lệ / timeout:
- Số dư ví không đủ → từ chối thanh toán, không trừ tiền; DB `CheckConstraint(balance >= 0)` bảo vệ ở tầng CSDL.
- Webhook nạp tiền gửi lặp → chỉ cộng đúng 1 lần.
- Gọi `refund_to_wallet(order)` lần 2 cho cùng đơn → chặn trùng, không hoàn 2 lần.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `payments.Wallet`, `payments.WalletTopUp`, `payments.WalletTransaction`, `payments.Payment`, `orders.Order`.
- Contract bàn giao: `payments.services.wallet_service.refund_to_wallet(order)` cho Trang (`REQ-PAY-07`).
Acceptance:
- Nạp ví dùng nội dung `NAP` + mã, cộng đúng 1 lần, ghi `WalletTransaction`.
- Trả đơn bằng ví chỉ khi đủ số dư, atomic cùng hoàn tất đơn, số dư không bao giờ âm.
- `refund_to_wallet(order)` idempotent, mỗi đơn hoàn tối đa 1 lần.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Trang & Phát | Dependency: `REQ-PAY-02`.
Bằng chứng kiểm tra: Test nạp tiền + replay webhook, test thanh toán đủ/thiếu số dư + ràng buộc không âm, test `refund_to_wallet` gọi 2 lần.
```

---

## Issue 9 — `[ORDER-06] Chương trình giới thiệu bạn bè (Referral)`

- **Labels:** `module:orders`, `priority:P2`, `type:feature`
- **Milestone:** `Week 8` (T7–T8)

```text
REQ / issue: REQ-ORDER-06 (EPIC-ORDER)
Actor và mục tiêu: Là Học viên, tôi muốn giới thiệu bạn bè để khi bạn mua đơn đầu tiên thì cả hai cùng nhận voucher.
Điều kiện trước / quyền: User đã đăng nhập; mỗi user có một mã giới thiệu duy nhất.
Luồng chính (đánh số bước):
1. Mỗi user được sinh mã giới thiệu duy nhất.
2. Bạn mới đăng ký với mã giới thiệu (ghi nhận quan hệ `Referral` trạng thái `registered`).
3. Khi bạn mới thanh toán thành công đơn đầu tiên (lắng nghe `order_paid`), hệ thống phát voucher thưởng cho cả người giới thiệu và người được giới thiệu (đánh dấu `rewarded` một lần duy nhất).
Nhánh lỗi / ngoại lệ / timeout:
- Tự nhập mã giới thiệu của chính mình → chặn.
- Đơn đầu tiên không thanh toán hoặc bị hủy → không phát voucher.
- Lạm dụng nhiều tài khoản / phát thưởng lặp → chặn bằng ràng buộc duy nhất và kiểm tra chống lạm dụng cơ bản.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `orders.Referral`, `orders.Voucher`.
- Đọc: `accounts.User`, signal `order_paid`.
Acceptance:
- Mỗi user có 1 mã giới thiệu; bạn mới mua đơn đầu tiên thì cả hai nhận voucher; chặn tự giới thiệu và lạm dụng.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Phát | Dependency: `REQ-ORDER-03`, `order_paid`.
Bằng chứng kiểm tra: Test tự giới thiệu bị chặn, test đơn đầu tiên thành công cấp voucher cho cả 2, test đơn thứ 2 không cấp lại.
```

---

## Issue 10 — `[PAY-08][PAY-09][PAY-10] Hóa đơn PDF, Lịch sử giao dịch Excel & Biểu đồ doanh thu`

- **Labels:** `module:payments`, `priority:P2`, `type:feature`
- **Milestone:** `Week 8` (T8–T9)

```text
REQ / issue: REQ-PAY-08, REQ-PAY-09, REQ-PAY-10 (EPIC-PAY)
Actor và mục tiêu:
- Học viên tải hóa đơn PDF cho đơn đã thanh toán của chính mình.
- Admin lọc lịch sử giao dịch, xuất Excel khớp bộ lọc và xem biểu đồ doanh thu (Chart.js) theo ngày/tuần/tháng.
Điều kiện trước / quyền:
- Hóa đơn PDF: chỉ chủ đơn hoặc Admin, và chỉ khi `order.status == paid`.
- Lịch sử giao dịch, xuất Excel và biểu đồ doanh thu: chỉ Admin (backend cưỡng chế).
Luồng chính (đánh số bước):
1. Tải PDF (`REQ-PAY-08`): kiểm tra quyền + trạng thái `paid` → render PDF gồm mã đơn, danh sách khóa, giá snapshot, giảm giá, tổng thanh toán và ngày thanh toán.
2. Lịch sử & Excel (`REQ-PAY-09`): Admin lọc theo `status`, `method` (`sepay`/`wallet`) và khoảng thời gian → xuất file `.xlsx` từ đúng queryset đang lọc.
3. Doanh thu (`REQ-PAY-10`): tổng hợp theo ngày/tuần/tháng, chỉ cộng đơn đã thanh toán và trừ đơn đã hoàn tiền → trả JSON cho Chart.js.
Nhánh lỗi / ngoại lệ / timeout:
- Tải PDF cho đơn `pending`/`expired` hoặc đơn người khác → 403/400.
- Non-admin gọi trang/API báo cáo hoặc xuất Excel → 403.
- Bộ lọc không có dữ liệu → hiển thị trạng thái rỗng thân thiện.
Dữ liệu đọc/ghi, API/event và ownership:
- Đọc (Hiếu): `orders.Order`, `orders.OrderItem`, `payments.Payment`, `payments.WalletTransaction`.
Acceptance:
- PDF chỉ xuất cho đơn đã thanh toán, đủ thông tin, đúng quyền chủ đơn/Admin.
- Xuất Excel khớp chính xác bộ lọc và dữ liệu `Payment` trong CSDL.
- Biểu đồ Chart.js theo ngày/tuần/tháng tính đúng doanh thu thuần (đã thanh toán trừ hoàn tiền).
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Trang | Dependency: `REQ-PAY-02`, `REQ-PAY-06`, `REQ-PAY-07`.
Bằng chứng kiểm tra: Test quyền tải PDF/Excel/Chart, test số liệu doanh thu trừ đơn hoàn tiền, test file PDF/Excel sinh hợp lệ.
```

---

## Issue 11 — `[ORDER-07] Tặng khóa học cho bạn qua email (Gift Code)`

- **Labels:** `module:orders`, `priority:P3`, `type:feature`
- **Milestone:** `Week 9`

```text
REQ / issue: REQ-ORDER-07 (EPIC-ORDER)
Actor và mục tiêu: Là Học viên, tôi muốn mua tặng khóa học cho bạn qua email bằng mã nhận quà dùng một lần.
Điều kiện trước / quyền: Chỉ triển khai sau khi hoàn thành toàn bộ P1 và P2. Người nhận phải đăng nhập để kích hoạt mã.
Luồng chính (đánh số bước):
1. Người mua thanh toán đơn tặng khóa học kèm email người nhận.
2. Sau khi `order_paid`, hệ thống sinh `GiftCode` duy nhất và gửi email chứa mã (best-effort/log).
3. Người nhận đăng nhập, nhập mã nhận quà → trong `transaction.atomic()` + `select_for_update()`, xác nhận mã chưa kích hoạt, đánh dấu đã dùng và tạo `Enrollment`.
Nhánh lỗi / ngoại lệ / timeout:
- Mã sai, đã dùng hoặc người nhận đã sở hữu khóa → từ chối kèm thông báo rõ.
- Mã chưa kích hoạt → tuyệt đối không cấp quyền học.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Hiếu): `orders.GiftCode`.
- Contract: tạo `learning.Enrollment` (Trang), gửi mail qua `notifications` (Phát).
Acceptance:
- Gửi mã nhận quà tới email người nhận; kích hoạt thì tạo Enrollment; mã chỉ dùng 1 lần; chưa kích hoạt không cấp quyền.
Owner / reviewer / dependency: Owner: Hiếu | Reviewer: Trang | Dependency: `REQ-PAY-02`, `learning.Enrollment`, `notifications`.
Bằng chứng kiểm tra: Test kích hoạt thành công 1 lần, test dùng lại bị chặn, test chưa kích hoạt không có Enrollment.
```
