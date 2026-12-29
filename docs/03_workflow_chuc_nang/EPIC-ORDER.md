# Workflow EPIC-ORDER Giỏ hàng, Đơn hàng & Khuyến mãi

## Luồng chung

1. Học viên sửa cart/tạo order/áp promotion → check quyền sở hữu, trùng item, hạn và mức giá → tính giá dùng service chung, lưu snapshot → khóa lượt promotion khi cập nhật → trả order/history theo owner.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-ORDER-01 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn thêm, xóa và cập nhật giỏ hàng để chọn khóa muốn mua.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Chặn thêm khóa đã sở hữu; không thêm trùng một khóa hai lần; tổng tiền cập nhật ngay khi thay đổi giỏ.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-ORDER-02 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn đặt hàng và xem lại lịch sử đơn.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Đơn lưu giá tại thời điểm mua; mã đơn dạng LH20261219001 chỉ gồm chữ và số; đơn chưa thanh toán sau 30 phút tự hết hạn; lịch sử chỉ hiện đơn của chính mình.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-ORDER-03 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn nhập mã voucher để được giảm giá.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Voucher có phần trăm, mức giảm tối đa, hạn dùng và số lượt; mã hết hạn hoặc hết lượt bị từ chối kèm lý do; trừ lượt trong transaction.atomic() với select_for_update() nên không bị dùng vượt số lượt khi nhiều người dùng cùng lúc.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-ORDER-04 — Must/P1

- **Actor/mục tiêu:** Là Sinh viên, tôi muốn được giảm thêm khi dùng email .edu.vn.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Email kết thúc bằng .edu.vn được cộng thêm mức giảm học bổng; email khác không được áp dụng; mức giảm tối đa theo cấu hình.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-ORDER-05 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn mua combo và săn flash sale có đồng hồ đếm ngược để tiết kiệm.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Combo gồm nhiều khóa với giá ưu đãi; flash sale có thời gian bắt đầu và kết thúc; hết giờ giá tự trở về giá gốc; mọi nơi tính giá đều gọi hàm get_effective_price(course).
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-ORDER-06 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn giới thiệu bạn bè để cả hai cùng nhận voucher.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`, dời sang đầu T4 theo `DEC-008`)* / T4 (13/01)
- **Điều kiện nghiệm thu:** Mỗi user có một mã giới thiệu; bạn mới đăng ký bằng mã và mua đơn đầu tiên thì cả hai nhận voucher; chặn tự giới thiệu và nhiều tài khoản lạm dụng.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-ORDER-07 — Could/P3

- **Actor/mục tiêu:** Là Học viên, tôi muốn tặng khóa học cho bạn qua email.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T4 (11/01–14/01, P3 sau P1/P2)
- **Điều kiện nghiệm thu:** Hệ thống gửi mã nhận quà đến email người nhận; người nhận đăng nhập và kích hoạt thì tạo Enrollment; mã chỉ dùng được một lần; mã chưa kích hoạt không cấp quyền học.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-ORDER` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
