# Workflow EPIC-AUTH Xác thực, phân quyền & Quản lý người dùng

## Luồng chung

1. Actor gửi form hoặc Admin thao tác → validate dữ liệu/tài khoản/role → xử lý session/reset/profile/role đúng acceptance → lưu kết quả → trả route hoặc lỗi chung/403/404.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-AUTH-01 — Must/P1

- **Actor/mục tiêu:** Là Khách, tôi muốn đăng ký tài khoản bằng email và mật khẩu để học và mua khóa học.
- **Owner / lịch:** Phát / T1–T2 (21/12–03/01)
- **Điều kiện nghiệm thu:** Email không trùng; mật khẩu được băm, không lưu rõ; vai trò mặc định là học viên; lỗi nhập liệu hiện thông báo tiếng Việt ngay tại ô nhập.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AUTH-02 — Must/P1

- **Actor/mục tiêu:** Là người dùng, tôi muốn đăng nhập và đăng xuất để dùng đúng chức năng theo vai trò.
- **Owner / lịch:** Phát / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Sai thông tin chỉ hiện thông báo chung, không tiết lộ email có tồn tại hay không; tài khoản bị khóa không đăng nhập được; đăng nhập đúng thì chuyển về trang theo vai trò.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AUTH-03 — Must/P1

- **Actor/mục tiêu:** Là người dùng, tôi muốn đặt lại mật khẩu qua email khi quên.
- **Owner / lịch:** Phát / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Gửi liên kết đặt lại có thời hạn (cấu hình 30 phút); dùng xong liên kết hết hiệu lực ngay; mật khẩu mới tối thiểu 8 ký tự.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AUTH-04 — Must/P1

- **Actor/mục tiêu:** Là hệ thống, tôi cần phân quyền 3 vai trò (Admin, Giảng viên, Học viên) để mỗi trang chỉ đúng vai trò được vào.
- **Owner / lịch:** Phát / T2 (bàn giao 29/12)
- **Điều kiện nghiệm thu:** Decorator role_required chặn đúng theo vai trò; sai quyền trả trang 403; chưa đăng nhập thì chuyển về trang đăng nhập; có trang 403 và 404 tùy chỉnh.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AUTH-05 — Should/P2

- **Actor/mục tiêu:** Là người dùng, tôi muốn đăng nhập bằng Google để không phải nhớ thêm mật khẩu.
- **Owner / lịch:** Phát / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Dùng django-allauth; email Google trùng với User có sẵn thì liên kết vào cùng một tài khoản; người mới mặc định là học viên; tài khoản đang bị khóa vẫn không vào được.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AUTH-06 — Must/P1

- **Actor/mục tiêu:** Là người dùng, tôi muốn xem và sửa hồ sơ, đổi ảnh đại diện.
- **Owner / lịch:** Phát / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Sửa được họ tên, số điện thoại, ảnh đại diện; ảnh chỉ nhận JPG hoặc PNG, tối đa 2 MB; không sửa được email và vai trò ở màn hình này.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AUTH-07 — Must/P1

- **Actor/mục tiêu:** Là Admin, tôi muốn quản lý người dùng để kiểm soát hệ thống.
- **Owner / lịch:** Phát / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Tìm user theo tên hoặc email; khóa và mở khóa tài khoản; đổi vai trò; Admin không thể tự khóa hoặc tự hạ quyền chính mình.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-AUTH` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
