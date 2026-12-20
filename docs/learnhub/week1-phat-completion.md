# Checklist tuần 1 — Đỗ Ngọc Phát

**Trạng thái:** các hạng mục triển khai tuần 1 hoàn tất; PR tuần 1 cần review/merge theo branch protection.

| Hạng mục | Trạng thái | Bằng chứng |
|---|---|---|
| Repo GitHub | Hoàn tất | Repo để public theo quyết định của chủ repo. |
| Bảo vệ `main` | Hoàn tất | Bắt buộc PR và ít nhất 1 review; bật enforce admins, conversation resolution; cấm force-push và xóa nhánh. |
| CODEOWNERS | Hoàn tất | File `CODEOWNERS` gán owner mặc định `@dongocphat007-ctrl`. |
| Cấu hình môi trường | Hoàn tất | Có `.gitignore`, `.env.example`, `requirements.txt`; `.env` không được commit. |
| PostgreSQL 16 | Hoàn tất | Container `learnhub-postgres` chạy qua Compose trên port local 55432. |
| Django và migration | Hoàn tất | `manage.py check` đạt; migration `accounts.0001_initial` và `0002_alter_user_role` đã áp dụng. |
| User/auth skeleton | Hoàn tất | User đăng nhập bằng email; role `admin`/`staff`; đăng ký public mặc định `staff`. |
| Đăng ký | Hoàn tất | GET trang đăng ký trả 200; POST tạo user trả redirect; role là `staff`; mật khẩu được băm. User kiểm tra đã được xóa sau đó. |
| ERD và README | Hoàn tất | ERD User và hướng dẫn chạy nằm trong `docs/learnhub/architecture/erd-user.md` và README gốc. |
| 8 GitHub issues | Hoàn tất | Issues #2–#9, liên kết ở `week1-phat-issue-drafts.md`. |
| Frontend layout | Hoàn tất | `npm run build` thành công. |
| PR tuần 1 | Chờ review | PR được tạo từ nhánh `codex/week1-phat-closeout` vào `main`; cần reviewer khác phê duyệt trước khi merge. |

## Quyết định role

SRS gốc ghi role mặc định là học viên. Theo yêu cầu tích hợp role của layout, LearnHub dùng `admin` (Quản trị viên tối cao) và `staff` (Cán bộ nhân viên); đăng ký công khai mặc định `staff`.
