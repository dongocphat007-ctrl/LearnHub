# Tuần 02 LearnHub

**Thời gian:** 28/12/2026–03/01/2027
**Mục tiêu:** Chốt ERD và model nền

## Demo cuối tuần

Đăng ký/đăng nhập; tạo khóa học trong Admin; migration chạy.

## Phân công tuần

- Cả nhóm chốt User, Course/Lesson, Enrollment, Order ERD.
- Phát hoàn thiện đăng ký/login/reset, role_required, 403/404.
- Nhi chốt Course/Lesson/Quiz; Hiếu chốt Cart/Order; Trang chốt Enrollment/Progress và base layout.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-AUTH-01 | EPIC-AUTH | Must / P1 | Phát | T1–2 | Là Khách, tôi muốn đăng ký tài khoản bằng email và mật khẩu. Email không trùng; mật khẩu được băm; lỗi nhập liệu hiện bằng tiếng Việt. Theo quyết định tích hợp với layout, role công khai mặc định là `staff` (Cán bộ nhân viên). |
| REQ-AUTH-02 | EPIC-AUTH | Must / P1 | Phát | T1–2 | Là người dùng, tôi muốn đăng nhập và đăng xuất để dùng đúng chức năng theo vai trò. Sai thông tin chỉ hiện thông báo chung, không tiết lộ email có tồn tại hay không; tài khoản bị khóa không đăng nhập được; đăng nhập đúng thì chuyển về trang theo vai trò. |
| REQ-AUTH-03 | EPIC-AUTH | Must / P1 | Phát | T1–2 | Là người dùng, tôi muốn đặt lại mật khẩu qua email khi quên. Gửi liên kết đặt lại có thời hạn (cấu hình 30 phút); dùng xong liên kết hết hiệu lực ngay; mật khẩu mới tối thiểu 8 ký tự. |
| REQ-AUTH-04 | EPIC-AUTH | Must / P1 | Phát | T2 | Là hệ thống, tôi cần phân quyền 3 vai trò (Admin, Giảng viên, Học viên) để mỗi trang chỉ đúng vai trò được vào. Decorator role_required chặn đúng theo vai trò; sai quyền trả trang 403; chưa đăng nhập thì chuyển về trang đăng nhập; có trang 403 và 404 tùy chỉnh. |
| REQ-COURSE-01 | EPIC-COURSE | Must / P1 | Nhi | T2–4 | Là Giảng viên, tôi muốn tạo và sửa khóa học (tên, mô tả, ảnh bìa, giá, danh mục) để mở bán. Chỉ chủ khóa mới sửa được; trạng thái mặc định là nháp; giá không âm; mỗi khóa thuộc đúng một danh mục. |
| REQ-COURSE-02 | EPIC-COURSE | Must / P1 | Nhi | T2–4 | Là Giảng viên, tôi muốn tổ chức chương và bài học, tải video, tài liệu hoặc gắn link YouTube, Drive. Sắp xếp được thứ tự chương và bài và lưu đúng thứ tự; chỉ nhận link hợp lệ hoặc tệp đúng định dạng và dung lượng cho phép; xóa chương hoặc bài có bước xác nhận. |
| REQ-ORDER-01 | EPIC-ORDER | Must / P1 | Hiếu | T2–4 | Là Học viên, tôi muốn thêm, xóa và cập nhật giỏ hàng để chọn khóa muốn mua. Chặn thêm khóa đã sở hữu; không thêm trùng một khóa hai lần; tổng tiền cập nhật ngay khi thay đổi giỏ. |
| REQ-ORDER-02 | EPIC-ORDER | Must / P1 | Hiếu | T2–4 | Là Học viên, tôi muốn đặt hàng và xem lại lịch sử đơn. Đơn lưu giá tại thời điểm mua; mã đơn dạng LH20261219001 chỉ gồm chữ và số; đơn chưa thanh toán sau 30 phút tự hết hạn; lịch sử chỉ hiện đơn của chính mình. |
| REQ-LEARN-01 | EPIC-LEARN | Must / P1 | Trang | T2–4 | Là Học viên, tôi muốn có trang «Khóa học của tôi» để vào học các khóa đã mua. Enrollment được tạo khi đơn thanh toán xong; chỉ hiện khóa đã sở hữu; mỗi cặp học viên–khóa chỉ có một Enrollment. |
| REQ-LEARN-02 | EPIC-LEARN | Must / P1 | Trang | T2–4 | Là Học viên, tôi muốn xem bài, đánh dấu hoàn thành và theo dõi tiến độ phần trăm. Player phát video hoặc hiển thị tài liệu; đánh dấu hoàn thành lưu LessonProgress; thanh tiến độ đúng với hàm get_progress_percent(user, course); học viên chưa mua không vào được bài (trừ bài xem thử). |
| REQ-RADAR-01 | EPIC-RADAR | Should / P2 | Nhi | T2, T5–6 | Là Giảng viên, tôi muốn gắn chủ đề (topic) cho từng câu quiz để hệ thống biết câu đó kiểm tra phần kiến thức nào. Model Topic thuộc Course; Question.topic cho phép trống; khi AI sinh quiz thì tự gán topic cho từng câu; giảng viên sửa được topic trước khi xuất bản. |
| REQ-RADAR-02 | EPIC-RADAR | Should / P2 | Trang | T2, T4–5 | Là hệ thống, tôi cần lưu chi tiết từng câu học viên đã trả lời để tính mức nắm vững. Model QuizAttempt và AttemptAnswer lưu câu hỏi, đáp án chọn, đúng hay sai và thời điểm; được chốt trong ERD cuối T2. |
| REQ-UI-01 | EPIC-UI | Must / P1 | Trang | T1–3 | Là người dùng, tôi muốn trang chủ, danh sách và chi tiết khóa học rõ ràng để dễ tìm và chọn khóa. Layout có sẵn được chuyển thành base.html và các template kế thừa; có trang chủ, danh sách và chi tiết khóa học; phân trang danh sách. |
| REQ-UI-02 | EPIC-UI | Must / P1 | Trang | T1–3 | Là người dùng, tôi muốn tìm khóa học theo từ khóa và lọc kết quả. Dùng full-text search PostgreSQL (SearchVector) trên tên và mô tả; lọc theo danh mục và mức giá; kết quả rỗng hiện thông báo thân thiện. |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

