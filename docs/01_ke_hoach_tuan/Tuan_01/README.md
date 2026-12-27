# Tuần 01 LearnHub

**Thời gian:** 21/12/2026–27/12/2026
**Mục tiêu:** Khởi động repo, môi trường, layout và chốt ERD

## Demo cuối tuần

Cả nhóm chạy PostgreSQL 16; trang chủ dùng layout.

## Phân công tuần

- Phát: repo public theo quyết định của chủ repo, branch protection, CODEOWNERS, env, Docker DB, khung Django, README, ERD User, auth skeleton.
- Hiếu: Projects, issue, ERD Cart/Order/Payment, khung model, khảo sát sandbox payment.
- Nhi: milestones/labels, issue, ERD Course/Lesson/Quiz, model và Django Admin.
- Trang: issue, ERD Enrollment/Progress, base template, home/list/detail.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-AUTH-01 | EPIC-AUTH | Must / P1 | Phát | T1–2 | Là Khách, tôi muốn đăng ký tài khoản bằng email và mật khẩu. Email không trùng; mật khẩu được băm; lỗi nhập liệu hiện bằng tiếng Việt. Theo quyết định tích hợp với layout, role công khai mặc định là `staff` (Cán bộ nhân viên). |
| REQ-AUTH-02 | EPIC-AUTH | Must / P1 | Phát | T1–2 | Là người dùng, tôi muốn đăng nhập và đăng xuất để dùng đúng chức năng theo vai trò. Sai thông tin chỉ hiện thông báo chung, không tiết lộ email có tồn tại hay không; tài khoản bị khóa không đăng nhập được; đăng nhập đúng thì chuyển về trang theo vai trò. |
| REQ-AUTH-03 | EPIC-AUTH | Must / P1 | Phát | T1–2 | Là người dùng, tôi muốn đặt lại mật khẩu qua email khi quên. Gửi liên kết đặt lại có thời hạn (cấu hình 30 phút); dùng xong liên kết hết hiệu lực ngay; mật khẩu mới tối thiểu 8 ký tự. |
| REQ-UI-01 | EPIC-UI | Must / P1 | Trang | T1–3 | Là người dùng, tôi muốn trang chủ, danh sách và chi tiết khóa học rõ ràng để dễ tìm và chọn khóa. Layout có sẵn được chuyển thành base.html và các template kế thừa; có trang chủ, danh sách và chi tiết khóa học; phân trang danh sách. |
| REQ-UI-02 | EPIC-UI | Must / P1 | Trang | T1–3 | Là người dùng, tôi muốn tìm khóa học theo từ khóa và lọc kết quả. Dùng full-text search PostgreSQL (SearchVector) trên tên và mô tả; lọc theo danh mục và mức giá; kết quả rỗng hiện thông báo thân thiện. |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-OPS-01 | EPIC-OPS | Must / P1 | Phát | T1 | Là nhóm phát triển, chúng tôi cần môi trường giống nhau trên mọi máy. Repo learnhub có branch protection; docker-compose.yml chạy PostgreSQL 16; có .env.example, requirements.txt và README hướng dẫn chạy; cả nhóm chạy được migrate thành công. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

