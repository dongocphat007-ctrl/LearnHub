# ERD cho Cart, Order, Payment & Wallet — LearnHub

> **Owner hiện hành:** Đỗ Ngọc Phát (`orders`, `payments` — tiếp quản từ Nguyễn Phan Minh Hiếu ngày `29/12/2026` theo `DEC-010`; nền tảng Tuần 1 do Hiếu khởi tạo)
> **Phạm vi REQ:** `REQ-ORDER-01`–`07`, `REQ-PAY-01`–`06`, `08`–`10` (và contract `refund_to_wallet(order)` cho `REQ-PAY-07` của Trang)
> **Cập nhật:** Tuần 1 (khởi tạo khung P1 + chuẩn bị mở rộng P2/P3)

## 1. Sơ đồ ERD tổng thể

```mermaid
erDiagram
    USER ||--o| CART : "owns (1-1)"
    CART ||--o{ CART_ITEM : "contains"
    COURSE ||--o{ CART_ITEM : "referenced_by"

    USER ||--o{ ORDER : "places"
    VOUCHER ||--o{ ORDER : "applied_to (optional)"
    ORDER ||--|{ ORDER_ITEM : "snapshots"
    COURSE ||--o{ ORDER_ITEM : "referenced_by"

    ORDER ||--o{ PAYMENT : "paid_by"
    PAYMENT ||--o{ PAYMENT_RECONCILIATION_LOG : "audited_by"
    USER ||--o{ PAYMENT_RECONCILIATION_LOG : "reviewed_by (admin)"

    USER ||--o| WALLET : "owns (1-1)"
    WALLET ||--o{ WALLET_TOPUP : "funded_by"
    WALLET ||--o{ WALLET_TRANSACTION : "records"
    ORDER ||--o{ WALLET_TRANSACTION : "linked_order (optional)"
    PAYMENT ||--o{ WALLET_TRANSACTION : "linked_payment (optional)"

    USER {
        bigint id PK
        varchar email UK "accounts.User (Phát)"
        varchar role
    }

    COURSE {
        bigint id PK "courses.Course (Nhi - bàn giao cuối T2)"
        varchar title
        decimal price
    }

    CART {
        bigint id PK
        bigint user_id FK "UK"
        datetime created_at
        datetime updated_at
    }

    CART_ITEM {
        bigint id PK
        bigint cart_id FK
        bigint course_id "FK courses.Course sau T2"
        datetime added_at
    }

    VOUCHER {
        bigint id PK
        varchar code UK
        smallint discount_percent "1..100"
        decimal max_discount_amount
        datetime valid_from
        datetime valid_until
        int usage_limit
        int used_count "lock select_for_update"
        boolean is_active
        datetime created_at
    }

    ORDER {
        bigint id PK
        varchar order_code UK "LHYYYYMMDDNNN (alphanumeric)"
        bigint user_id FK
        bigint voucher_id FK "nullable"
        varchar status "pending|paid|expired|cancelled|needs_reconciliation|refunded"
        decimal subtotal_amount
        decimal voucher_discount_amount
        decimal edu_discount_amount
        decimal total_amount
        datetime expires_at "created_at + 30 min"
        datetime paid_at "nullable"
        datetime created_at
        datetime updated_at
    }

    ORDER_ITEM {
        bigint id PK
        bigint order_id FK
        bigint course_id "FK courses.Course sau T2"
        varchar course_title_snapshot
        decimal original_price_snapshot
        decimal unit_price_snapshot
        datetime created_at
    }

    PAYMENT {
        bigint id PK
        bigint order_id FK
        varchar provider "sepay|wallet|manual"
        varchar method "bank_transfer_qr|wallet"
        varchar status "pending|succeeded|failed|needs_reconciliation|refunded"
        decimal amount "so tien can thu"
        decimal received_amount "so tien thuc nhan, nullable"
        varchar transfer_content "ma don chi chu va so"
        varchar provider_transaction_id UK "nullable, dedupe webhook"
        jsonb raw_response "doi soat REQ-PAY-02"
        datetime paid_at "nullable"
        datetime created_at
        datetime updated_at
    }

    PAYMENT_RECONCILIATION_LOG {
        bigint id PK
        bigint payment_id FK
        bigint actor_id FK "accounts.User (admin)"
        varchar action "flagged|approved|rejected"
        varchar previous_status
        varchar new_status
        text note
        datetime created_at
    }

    WALLET {
        bigint id PK
        bigint user_id FK "UK"
        decimal balance "CHECK >= 0"
        datetime created_at
        datetime updated_at
    }

    WALLET_TOPUP {
        bigint id PK
        bigint wallet_id FK
        varchar topup_code UK "NAP + ma duy nhat"
        decimal amount
        varchar status "pending|succeeded|failed|needs_reconciliation"
        varchar provider_transaction_id UK "nullable, dedupe webhook"
        jsonb raw_response
        datetime created_at
        datetime completed_at "nullable"
    }

    WALLET_TRANSACTION {
        bigint id PK
        bigint wallet_id FK
        varchar transaction_type "topup|payment|refund"
        decimal amount
        decimal balance_before
        decimal balance_after
        varchar reference_code
        bigint order_id FK "nullable"
        bigint payment_id FK "nullable"
        varchar idempotency_key UK
        text note
        datetime created_at
    }
```

---

## 2. Quy tắc dữ liệu & Ràng buộc trọng yếu

1. **Tách app rõ ràng theo ownership:**
   - App `orders`: `Cart`, `CartItem`, `Voucher`, `Order`, `OrderItem` (T5–T9 bổ sung `Combo`, `FlashSale`, `Referral`, `GiftCode`).
   - App `payments`: `Payment`, `PaymentReconciliationLog`, `Wallet`, `WalletTopUp`, `WalletTransaction`.
2. **Dependency `courses.Course` ở Tuần 1:**
   - Theo `Ma_tran_phan_cong.md`, Nhi bàn giao `courses.Course` vào **cuối Tuần 2**.
   - Trong migration khởi đầu Tuần 1, `CartItem.course_id` và `OrderItem.course_id` tạm dùng `BigIntegerField` (kèm `UniqueConstraint(fields=["cart", "course_id"])` cho `CartItem`). Sau khi app `courses` được merge, Phát (tiếp quản `orders` theo `DEC-010`) tạo migration `orders.0002_*` chuyển sang `ForeignKey("courses.Course", on_delete=models.PROTECT)`.
3. **Đơn vị tiền tệ (VND):**
   - Dùng `DecimalField(max_digits=12, decimal_places=0)` thay vì `FloatField` để tránh sai số dấu phẩy động và giữ nhất quán với PostgreSQL `NUMERIC(12, 0)`.
4. **Snapshot giá (`REQ-ORDER-02`):**
   - `OrderItem` lưu `course_title_snapshot`, `original_price_snapshot`, `unit_price_snapshot` tại thời điểm tạo đơn; thay đổi giá khóa học sau đó không làm biến động đơn cũ và hóa đơn PDF (`REQ-PAY-08`).
5. **Chống race condition & Idempotency:**
   - `Voucher.used_count`: luôn trừ lượt trong `transaction.atomic()` với `select_for_update()` + DB `CheckConstraint(used_count <= usage_limit)`.
   - `Payment.provider_transaction_id` và `WalletTopUp.provider_transaction_id`: `unique=True` (cho phép `NULL` khi chưa có giao dịch từ cổng) để chặn webhook replay.
   - `Wallet.balance`: có DB `CheckConstraint(balance >= 0)` đảm bảo số dư không bao giờ âm (`REQ-PAY-06`).
   - `WalletTransaction.idempotency_key`: `unique=True` để mọi thao tác nạp/trừ/hoàn tiền chỉ ghi nhận đúng một lần.
6. **Contract liên module cần chốt:**
   - `order_paid` signal (Phát bàn giao cuối T2 — `03/01`): phát sau khi `Order` chuyển `paid` trong `transaction.on_commit(...)` để `learning` (Trang) cấp quyền, `lecturer` (Giang Anh) ghi 70% thu nhập và `notifications` (Phát) gửi thông báo.
   - `refund_to_wallet(order)` (Phát bàn giao cuối T3 — `10/01`): hoàn tiền vào ví kèm `WalletTransaction(transaction_type="refund")` với `idempotency_key=f"refund:order:{order.pk}"` để mỗi đơn hoàn tối đa một lần (`REQ-PAY-07`).
