# ERD khởi đầu cho tài khoản LearnHub

```mermaid
erDiagram
    USER {
        bigint id PK
        varchar email UK
        varchar password_hash
        varchar first_name
        varchar last_name
        varchar role
        boolean is_active
        boolean is_staff
        boolean is_superuser
        datetime date_joined
    }
```

`role` nhận một trong `admin`, `instructor`, `student`; tài khoản đăng ký công khai mặc định là `student`. Django lưu mật khẩu đã băm trong cột `password`; không lưu mật khẩu thuần. Email duy nhất là định danh đăng nhập. `is_staff`/`is_superuser` là cờ quản trị Django, không thay thế role nghiệp vụ. Trước khi migration đầu tiên được merge, các model liên module được chốt ở ERD chung.
