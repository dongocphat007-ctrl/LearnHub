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

`role` đồng nhất với layout: `admin` (Quản trị viên tối cao) và `staff` (Cán bộ nhân viên). Đăng ký công khai mặc định là `staff`; chỉ tài khoản đặc quyền được cấp `admin` qua cấu hình quản trị. Django lưu mật khẩu đã băm trong cột `password`; không lưu mật khẩu thuần. Email duy nhất là định danh đăng nhập. `is_staff`/`is_superuser` là cờ quyền truy cập Django admin, tách biệt với role nghiệp vụ trong layout.
