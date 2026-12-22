# Checklist tuần 1 — Nguyễn Phan Minh Hiếu

**Trạng thái:** Các hạng mục code, ERD, khảo sát sandbox và 11 GitHub issues (`#11`–`#21`) đã hoàn tất; còn 2 điểm phụ thuộc quyền/môi trường (tạo GitHub Project v2 cần scope `project` và kiểm thử lại trên PostgreSQL 16 khi bật Docker Desktop) + họp nhóm chốt `DEC-001` / `DEC-002`.

| Hạng mục | Trạng thái | Bằng chứng / Ghi chú |
|---|---|---|
| Labels & 11 GitHub Issues | Hoàn tất | Đã tạo labels `module:orders`, `module:payments`, `type:docs`, `needs-decision` và issues `#11`–`#21` trên `dongocphat007-ctrl/LearnHub`, liên kết tại `docs/learnhub/week1-hieu-issue-drafts.md`. |
| GitHub Project (v2) | Chờ cấp scope `project` | Đã có blueprint đầy đủ tại `docs/learnhub/github-project-setup.md`. Token `gh` hiện tại chỉ có scope `gist, read:org, repo` (thiếu `project` / `read:project`). |
| ERD Cart/Order/Payment/Wallet | Hoàn tất | `docs/learnhub/architecture/erd-order-payment.md` (10 bảng cốt lõi, ràng buộc, contract `order_paid` & `refund_to_wallet`). |
| Khung model & migration Django | Hoàn tất | App `orders` (`0001_initial`) và `payments` (`0001_initial`) kèm admin, `payments.signals.order_paid` và 9 unit tests. |
| Kiểm tra Django & Unit Tests | Đạt trên SQLite in-memory (chờ PostgreSQL 16) | `manage.py check` đạt không lỗi; `9/9` tests pass trên SQLite `:memory:`. Docker Desktop daemon trên máy hiện chưa chạy nên chưa chạy lại `migrate` trên PostgreSQL 16. |
| Khảo sát sandbox thanh toán | Hoàn tất (chờ nhóm chốt `DEC-001`) | `docs/learnhub/architecture/payment-sandbox-research.md` so sánh SePay + VietQR, VNPay Sandbox và MoMo Sandbox; đề xuất chốt SePay + VietQR + giả lập webhook `DEBUG=True`. |
| PR tuần 1 vào `develop` | Sẵn sàng / Chờ review | Nhánh `feature/orders-week1-foundation` → PR vào `develop` (liên kết `#11`), chờ thành viên khác review. |
