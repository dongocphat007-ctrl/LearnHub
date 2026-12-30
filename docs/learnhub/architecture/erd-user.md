# ERD Tài khoản, Học viên (nhân viên công ty) & Giảng viên thỉnh giảng (LearnHub)

> **Quy chuẩn bắt buộc theo `DEC-007` (27/12/2026):** Không để thành viên làm lộn đối tượng người dùng!
> - **Học viên (`student`)** là **nhân viên / cán bộ nội bộ trong công ty** → gắn với **Phòng ban (`Department`)** và **Chức vụ (`Position`)**.
> - **Giảng viên (`instructor`)** là **giảng viên thỉnh giảng công ty mời từ bên ngoài về dạy** → KHÔNG gắn phòng ban/chức vụ nội bộ, mà có hồ sơ chuyên môn riêng gồm **bằng cấp, trình độ, chứng chỉ, chuyên ngành, số năm kinh nghiệm, đơn vị công tác gốc, tiểu sử & thông tin liên hệ**.
> - **Quản trị viên (`admin`)** quản trị toàn hệ thống, danh mục phòng ban/chức vụ, hồ sơ giảng viên thỉnh giảng, duyệt khóa học và đối soát giao dịch.

## 1. Sơ đồ ERD chuẩn (chốt triển khai Tuần 2 — app `accounts`)

```mermaid
erDiagram
    USER ||--o| STUDENT_PROFILE : "has (role=student)"
    USER ||--o| INSTRUCTOR_PROFILE : "has (role=instructor)"
    DEPARTMENT ||--o{ STUDENT_PROFILE : "contains"
    POSITION ||--o{ STUDENT_PROFILE : "assigns"

    USER {
        bigint id PK
        varchar email UK
        varchar password_hash
        varchar first_name
        varchar last_name
        varchar phone
        varchar avatar
        varchar role "admin|instructor|student (T1 tạm: staff)"
        boolean is_active
        boolean is_staff
        boolean is_superuser
        datetime date_joined
    }

    DEPARTMENT {
        bigint id PK
        varchar code UK
        varchar name UK
        text description
    }

    POSITION {
        bigint id PK
        varchar code UK
        varchar name UK
        text description
    }

    STUDENT_PROFILE {
        bigint id PK
        bigint user_id FK "UK -> accounts.User"
        varchar employee_code UK "Mã nhân viên / học viên công ty"
        bigint department_id FK "nullable -> Department"
        bigint position_id FK "nullable -> Position"
        varchar work_unit "Đơn vị / chi nhánh / lớp đào tạo"
        date joined_company_date "nullable"
    }

    INSTRUCTOR_PROFILE {
        bigint id PK
        bigint user_id FK "UK -> accounts.User"
        varchar instructor_code UK "Mã giảng viên thỉnh giảng"
        varchar degree "Bằng cấp (Cử nhân, Thạc sĩ, Tiến sĩ...)"
        varchar qualification "Trình độ / Chức danh (Chuyên gia, Giảng viên chính, PGS.TS...)"
        text certificates "Chứng chỉ chuyên môn / sư phạm (AWS, PMP, IELTS...)"
        varchar specialty "Chuyên ngành / lĩnh vực giảng dạy"
        smallint years_of_experience "Số năm kinh nghiệm (>= 0)"
        varchar organization "Đơn vị công tác gốc (ngoài công ty)"
        text bio "Tiểu sử & thông tin giới thiệu giảng viên"
        varchar portfolio_url "Link hồ sơ / LinkedIn / Website"
        boolean is_verified "Admin xác minh hồ sơ thỉnh giảng"
    }
```

## 2. Quy ước chuyển đổi từ Tuần 1 sang Tuần 2

- **Hiện trạng Tuần 1 (migration `accounts.0001_initial`, `0002_alter_user_role`):** `User` đăng nhập bằng `email` (`username = None`), mật khẩu băm trong `password`, hiện đang lưu tạm 2 giá trị `admin` và `staff` (đăng ký công khai mặc định `staff`).
- **Chuẩn hóa đầu Tuần 2 (`#2`, `#4` — Phát owner migration `accounts.0003_+`):**
  - Mở rộng 3 vai trò chuẩn: `admin` (Quản trị viên), `instructor` (Giảng viên thỉnh giảng), `student` (Học viên — nhân viên công ty; đăng ký công khai mặc định `student`, migrate dữ liệu `staff` cũ sang `student`).
  - Tạo 4 bảng hồ sơ `Department`, `Position`, `StudentProfile`, `InstructorProfile` trong `backend/accounts/`.
  - `is_staff`/`is_superuser` là cờ quyền truy cập Django Admin, tách biệt với `role` nghiệp vụ.

## 3. Bảng nhắc nhanh chống làm lộn cho cả 4 thành viên (Phát, Nhi, Trang, Giang Anh)

| Vai trò | Là ai? | Thông tin bắt buộc hiển thị / lưu | Tuyệt đối KHÔNG làm lộn |
|---|---|---|---|
| **Học viên (`student`)** | Nhân viên / cán bộ nội bộ trong công ty | Họ tên, email, SĐT, avatar, **Mã nhân viên**, **Phòng ban**, **Chức vụ** | Không gán bằng cấp/hồ sơ thỉnh giảng hay quyền tạo khóa học. |
| **Giảng viên (`instructor`)** | Chuyên gia / giảng viên **thỉnh giảng** công ty mời về dạy | Họ tên, email, SĐT, avatar, **Mã giảng viên**, **Bằng cấp**, **Trình độ**, **Chứng chỉ**, **Chuyên ngành**, **Số năm kinh nghiệm**, **Đơn vị công tác gốc**, **Tiểu sử** | Không bắt nhập phòng ban/chức vụ nội bộ của công ty như học viên. |
| **Quản trị viên (`admin`)** | Quản trị hệ thống / bộ phận đào tạo | Quản lý tài khoản, phòng ban, chức vụ, xác minh giảng viên thỉnh giảng, duyệt khóa, đối soát, duyệt payout | Không tự khóa hoặc tự hạ quyền chính mình (`REQ-AUTH-07`). |
