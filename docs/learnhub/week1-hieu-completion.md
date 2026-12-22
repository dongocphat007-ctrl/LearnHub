# Checklist tuần 1 — Nguyễn Phan Minh Hiếu

**Trạng thái:** Toàn bộ hạng mục kỹ thuật Tuần 1 của Hiếu đã hoàn tất và kiểm chứng trên PostgreSQL 16; PR `#22` đã mở vào `develop` chờ reviewer duyệt; chỉ còn họp nhóm chốt `DEC-001` và `DEC-002` với Phát (nhóm trưởng).

| Hạng mục | Trạng thái | Bằng chứng / Ghi chú |
|---|---|---|
| Labels & 11 GitHub Issues | Hoàn tất | Đã tạo labels `module:orders`, `module:payments`, `type:docs`, `needs-decision` và issues `#11`–`#21` trên `dongocphat007-ctrl/LearnHub`, liên kết tại `docs/learnhub/week1-hieu-issue-drafts.md`. |
| GitHub Project (v2) | Hoàn tất | Đã tạo `LearnHub — 10-Week Delivery Board` tại `https://github.com/users/sidehieu03-collab/projects/4` (5 cột Board: `Backlog`, `Ready`, `In Progress`, `In Review`, `Done`), gắn đủ 11/11 issues `#11`–`#21`. |
| ERD Cart/Order/Payment/Wallet | Hoàn tất | `docs/learnhub/architecture/erd-order-payment.md` (10 bảng cốt lõi, ràng buộc, contract `order_paid` & `refund_to_wallet`). |
| Khung model & migration Django | Hoàn tất | App `orders` (`0001_initial`) và `payments` (`0001_initial`) kèm admin, `payments.signals.order_paid` và 9 unit tests. |
| Kiểm tra Django & Unit Tests trên PostgreSQL 16 | Hoàn tất | `docker compose up -d --wait` (`learnhub-postgres` Healthy trên port `55432`), `python backend/manage.py migrate` áp dụng thành công `orders.0001_initial` & `payments.0001_initial`, `python backend/manage.py test orders payments` đạt **9/9 tests OK** trên `test_learnhub` (PostgreSQL 16). |
| Khảo sát sandbox thanh toán | Hoàn tất (chờ nhóm chốt `DEC-001`) | `docs/learnhub/architecture/payment-sandbox-research.md` so sánh SePay + VietQR, VNPay Sandbox và MoMo Sandbox; đề xuất chốt SePay + VietQR + giả lập webhook `DEBUG=True`. |
| PR tuần 1 vào `develop` | Chờ review | PR `#22` (`https://github.com/dongocphat007-ctrl/LearnHub/pull/22`) từ nhánh `feature/orders-week1-foundation` vào `develop` (liên kết `#11`), chờ thành viên khác review. |
