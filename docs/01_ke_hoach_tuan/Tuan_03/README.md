# Tuần 03 LearnHub

**Thời gian:** 04/01–10/01/2027
**Mục tiêu:** CRUD khóa học, search, profile, Google login, AI service

## Demo cuối tuần

Giảng viên tạo khóa; học viên tìm khóa và thêm vào giỏ.

## Phân công tuần

- Phát: ask_ai quota/cache/fallback, Google OAuth, profile/admin users.
- Nhi: CRUD course/chapter/lesson; get_published_courses.
- Hiếu: cart/order.
- Trang: home/list/detail/search/filter/pagination/responsive.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-AUTH-05 | EPIC-AUTH | Should / P2 | Phát | T3 | Là người dùng, tôi muốn đăng nhập bằng Google để không phải nhớ thêm mật khẩu. Dùng django-allauth; email Google trùng với User có sẵn thì liên kết vào cùng một tài khoản; người mới mặc định là học viên; tài khoản đang bị khóa vẫn không vào được. |
| REQ-AUTH-06 | EPIC-AUTH | Must / P1 | Phát | T3 | Là người dùng, tôi muốn xem và sửa hồ sơ, đổi ảnh đại diện. Sửa được họ tên, số điện thoại, ảnh đại diện; ảnh chỉ nhận JPG hoặc PNG, tối đa 2 MB; không sửa được email và vai trò ở màn hình này. |
| REQ-AUTH-07 | EPIC-AUTH | Must / P1 | Phát | T3 | Là Admin, tôi muốn quản lý người dùng để kiểm soát hệ thống. Tìm user theo tên hoặc email; khóa và mở khóa tài khoản; đổi vai trò; Admin không thể tự khóa hoặc tự hạ quyền chính mình. |
| REQ-COURSE-01 | EPIC-COURSE | Must / P1 | Nhi | T2–4 | Là Giảng viên, tôi muốn tạo và sửa khóa học (tên, mô tả, ảnh bìa, giá, danh mục) để mở bán. Chỉ chủ khóa mới sửa được; trạng thái mặc định là nháp; giá không âm; mỗi khóa thuộc đúng một danh mục. |
| REQ-COURSE-02 | EPIC-COURSE | Must / P1 | Nhi | T2–4 | Là Giảng viên, tôi muốn tổ chức chương và bài học, tải video, tài liệu hoặc gắn link YouTube, Drive. Sắp xếp được thứ tự chương và bài và lưu đúng thứ tự; chỉ nhận link hợp lệ hoặc tệp đúng định dạng và dung lượng cho phép; xóa chương hoặc bài có bước xác nhận. |
| REQ-AI-01 | EPIC-AI | Must / P1 | Phát | T3 | Là nhóm phát triển, chúng tôi cần một dịch vụ ask_ai dùng chung để mọi tính năng AI gọi qua cùng một cổng. Hàm ask_ai(prompt, system=None) có giới hạn lượt gọi theo người dùng mỗi ngày, có cache kết quả; khi API lỗi hoặc hết hạn mức thì trả câu dự phòng thay vì báo lỗi hệ thống. |
| REQ-ORDER-01 | EPIC-ORDER | Must / P1 | Hiếu | T2–4 | Là Học viên, tôi muốn thêm, xóa và cập nhật giỏ hàng để chọn khóa muốn mua. Chặn thêm khóa đã sở hữu; không thêm trùng một khóa hai lần; tổng tiền cập nhật ngay khi thay đổi giỏ. |
| REQ-ORDER-02 | EPIC-ORDER | Must / P1 | Hiếu | T2–4 | Là Học viên, tôi muốn đặt hàng và xem lại lịch sử đơn. Đơn lưu giá tại thời điểm mua; mã đơn dạng LH20261219001 chỉ gồm chữ và số; đơn chưa thanh toán sau 30 phút tự hết hạn; lịch sử chỉ hiện đơn của chính mình. |
| REQ-LEARN-01 | EPIC-LEARN | Must / P1 | Trang | T2–4 | Là Học viên, tôi muốn có trang «Khóa học của tôi» để vào học các khóa đã mua. Enrollment được tạo khi đơn thanh toán xong; chỉ hiện khóa đã sở hữu; mỗi cặp học viên–khóa chỉ có một Enrollment. |
| REQ-LEARN-02 | EPIC-LEARN | Must / P1 | Trang | T2–4 | Là Học viên, tôi muốn xem bài, đánh dấu hoàn thành và theo dõi tiến độ phần trăm. Player phát video hoặc hiển thị tài liệu; đánh dấu hoàn thành lưu LessonProgress; thanh tiến độ đúng với hàm get_progress_percent(user, course); học viên chưa mua không vào được bài (trừ bài xem thử). |
| REQ-UI-01 | EPIC-UI | Must / P1 | Trang | T1–3 | Là người dùng, tôi muốn trang chủ, danh sách và chi tiết khóa học rõ ràng để dễ tìm và chọn khóa. Layout có sẵn được chuyển thành base.html và các template kế thừa; có trang chủ, danh sách và chi tiết khóa học; phân trang danh sách. |
| REQ-UI-02 | EPIC-UI | Must / P1 | Trang | T1–3 | Là người dùng, tôi muốn tìm khóa học theo từ khóa và lọc kết quả. Dùng full-text search PostgreSQL (SearchVector) trên tên và mô tả; lọc theo danh mục và mức giá; kết quả rỗng hiện thông báo thân thiện. |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

