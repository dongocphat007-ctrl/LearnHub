# Quy trình làm việc nhóm LearnHub

## Mỗi feature bắt đầu bằng issue

Issue cần REQ/EPIC, user story, owner duy nhất, tuần, workflow, preconditions/permissions, error paths, data/API dependencies, acceptance checklist và reviewer. Tránh task chung chung. Chia PR theo hành vi demo được.

## Git workflow

1. Cập nhật `develop`; tạo `feature/<app>-<slug>` hoặc `fix/<app>-<slug>`.
2. Chỉ sửa scope issue; không sửa migration của owner khác.
3. Commit Conventional Commits: `feat(app): ...`, `fix(app): ...`, `docs: ...`, `test(app): ...`.
4. Mở PR vào `develop`; nêu REQ/issue, thay đổi, cách kiểm tra, ảnh UI, rủi ro và checklist.
5. Reviewer không phải tác giả; xử lý comment rồi mới squash merge. Không push thẳng `main`/`develop`.
6. Cuối tuần nhóm trưởng chọn bản ổn định để release/tag theo repo policy.

## Họp và tiến độ

Đầu tuần chốt ưu tiên, owner, dependencies và demo; cập nhật mỗi ngày: hôm qua/hôm nay/blocker. Báo kẹt quá một ngày. Theo lộ trình rút gọn `DEC-006` (còn 3 tuần: `Week 2`–`Week 4`, kết thúc `17/01/2027`), demo nội bộ mỗi cuối tuần; rà soát phạm vi P3 vào cuối `Week 3` (`10/01`); đóng băng tính năng cuối ngày `14/01/2027`; `15–17/01/2027` chỉ regression, sửa lỗi, báo cáo và tổng duyệt demo.

## Django, dữ liệu và API

PostgreSQL 16; secrets chỉ trong `.env`; commit `.env.example` với placeholder. Owner app quản migration. Đặt business logic vào service, validate quyền ở backend. Truy vấn user/order/enrollment/note phải scope đúng owner. Tiền, voucher, wallet, refund, webhook dùng atomic/row lock/idempotency khi phù hợp. API/event liên module chốt payload và ngày bàn giao trước tích hợp.

## AI và dịch vụ ngoài

AI gọi qua service chung; key từ environment; timeout, quota, cache/fallback và log đã lọc dữ liệu. Chỉ đưa context tối thiểu sau khi xác thực ownership. AI không tự thanh toán, cấp quyền học, publish khóa, đổi role, approve payout hay chấm điểm cuối. AI-generated content cần người có vai trò review theo SRS.

## Definition of Done

Acceptance có bằng chứng cho luồng chính và các nhánh quyền/lỗi quan trọng; check/test phù hợp đã chạy và báo đúng kết quả; migration/contract/docs cập nhật; không có secret, dữ liệu thật, debug hoặc file tạm; UI có loading/empty/error/responsive; PR được người khác review.
