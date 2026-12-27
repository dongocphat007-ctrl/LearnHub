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

## Thiết kế ba vai trò cho LearnHub

| Giá trị | Tên hiển thị | Phạm vi dự kiến |
|---|---|---|
| `admin` | Quản trị viên | Quản lý tài khoản, hệ thống và duyệt nội dung. |
| `instructor` | Giảng viên | Soạn khóa học, bài học và quiz. |
| `student` | Học viên | Có hồ sơ học viên, phòng ban và chức vụ nếu có; theo dõi lớp, khóa học và tiến độ. |

Đây là thiết kế đích. Model hiện vẫn lưu `admin` và `staff`; form đăng ký hiện gán `staff`. Khi triển khai thiết kế mới, tài khoản đăng ký thông thường dự kiến là `student`.

## Thông tin tổ chức của học viên

Hồ sơ của cả ba nhóm có thể ghi nhận phòng ban và chức vụ. Học viên đang làm việc tại một đơn vị có thể có chức vụ như Chuyên viên hoặc Trưởng phòng. Nếu không có, hai thông tin này có thể để trống. Lớp và mã học viên được ghi trong hồ sơ học viên.

```mermaid
erDiagram
    DEPARTMENT o|--o{ PERSON_PROFILE : "phòng ban"
    POSITION o|--o{ PERSON_PROFILE : "chức vụ"
    PERSON_PROFILE ||--o| STUDENT_PROFILE : "hồ sơ học viên"
    PERSON_PROFILE ||--o| INSTRUCTOR_PROFILE : "hồ sơ giảng viên"
    STUDENT_PROFILE {
        string student_code
        string class_name
    }
    INSTRUCTOR_PROFILE {
        string instructor_code
        string specialty
    }
```

Sơ đồ mô tả thiết kế dự kiến, với mỗi hồ sơ có tối đa một phòng ban và một chức vụ.
