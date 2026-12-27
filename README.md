# LearnHub

LearnHub là ứng dụng đào tạo trực tuyến. Workspace hiện có frontend React và khung backend Django; các tính năng backend sẽ được bổ sung theo SRS và owner trong tài liệu nhóm.

## Frontend

```powershell
pnpm install
pnpm dev
```

CSS của trang đăng ký Django được tạo từ `src/styles/global.css` và `tailwind.config.js` của layout. Sau khi đổi layout hoặc template, chạy `npm run build:django-css` để cập nhật CSS trong Django.

## Backend Django và PostgreSQL 16

Yêu cầu Python 3.12 trở lên và Docker Desktop. Tại thư mục gốc:

```powershell
Copy-Item .env.example .env
python -m venv backend/.venv
backend/.venv/Scripts/python.exe -m pip install -r requirements.txt
docker compose up -d db
backend/.venv/Scripts/python.exe backend/manage.py makemigrations accounts
backend/.venv/Scripts/python.exe backend/manage.py migrate
backend/.venv/Scripts/python.exe backend/manage.py runserver 127.0.0.1:8000
```

Trang chủ LearnHub: `http://127.0.0.1:8000/`; màn hình đăng ký tuần 1: `http://127.0.0.1:8000/accounts/register/`. Tạo admin local bằng `backend/.venv/Scripts/python.exe backend/manage.py createsuperuser`.

## Tài liệu

- [ERD User](docs/learnhub/architecture/erd-user.md)
- [Issue drafts tuần 1 của Đỗ Ngọc Phát](docs/learnhub/week1-phat-issue-drafts.md)
- Kế hoạch tuần, quy định báo cáo và workflow nhóm: thư mục `docx/`.

