# Workflow EPIC-PAY Thanh toán SePay, Ví & Hoàn tiền

## Luồng chung

1. Học viên chọn payment/QR/wallet hoặc provider gửi webhook → xác thực secret/signature, amount, order và transaction ID → atomic + row lock, dedupe → cập nhật Payment/Order, Enrollment, order_paid → thành công, pending, reconciliation hoặc refund.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-PAY-01 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn thanh toán đơn bằng chuyển khoản ngân hàng quét mã QR.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Trang thanh toán hiện mã QR, số tài khoản, số tiền và nội dung chuyển khoản là mã đơn (chỉ chữ và số); hiện trạng thái chờ thanh toán và tự cập nhật khi đơn được xác nhận.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-02 — Must/P1

- **Actor/mục tiêu:** Là hệ thống, tôi cần nhận webhook từ SePay để tự xác nhận đơn đã thanh toán.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T2 (bàn giao order_paid 03/01)
- **Điều kiện nghiệm thu:** Endpoint webhook kiểm tra khóa API trong header, sai khóa thì từ chối; lưu mã giao dịch SePay để không xử lý trùng; tách mã đơn từ nội dung và so khớp số tiền; xử lý trong transaction.atomic() với select_for_update(); thành công thì cập nhật Payment, tạo Enrollment và bắn signal order_paid; lưu Payment.raw_response để đối soát.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-03 — Must/P1

- **Actor/mục tiêu:** Là Admin, tôi muốn xử lý các giao dịch bị lệch để không mất tiền của học viên.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Chuyển thiếu, chuyển thừa hoặc sai nội dung thì đơn không tự xác nhận mà vào trạng thái «cần đối soát»; Admin xem được danh sách này và xác nhận hoặc từ chối thủ công; mọi thao tác được ghi log.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-04 — Should/P2

- **Actor/mục tiêu:** Là nhóm phát triển, chúng tôi muốn giả lập webhook khi demo để không phụ thuộc mạng và ngân hàng.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Lệnh hoặc nút giả lập webhook chỉ bật khi DEBUG=True; khi tắt DEBUG thì không truy cập được; luồng giả lập đi qua cùng hàm xử lý với webhook thật.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-05 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn nạp tiền vào ví LearnHub bằng chuyển khoản.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Mỗi lần nạp có mã nạp riêng, nội dung dạng NAP + mã; webhook khớp mã và số tiền thì cộng số dư; mỗi giao dịch chỉ cộng một lần; mọi biến động ghi vào WalletTransaction.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-06 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn trả đơn bằng số dư ví để thanh toán nhanh.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T3 (bàn giao refund_to_wallet 10/01)
- **Điều kiện nghiệm thu:** Chỉ cho trả khi đủ số dư; trừ ví và hoàn tất đơn trong cùng một transaction; số dư không bao giờ âm.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-07 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn yêu cầu hoàn tiền khi khóa học không phù hợp.
- **Owner / lịch:** Trang / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Chỉ hợp lệ khi trong 7 ngày kể từ lúc mua và tiến độ dưới 20%; hợp lệ thì gọi refund_to_wallet(order) của Phát rồi thu hồi quyền học; mỗi đơn hoàn tối đa một lần; không hợp lệ thì báo rõ lý do.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-08 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn tải hóa đơn PDF cho đơn đã thanh toán.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Chỉ đơn đã thanh toán mới xuất được; hóa đơn có mã đơn, khóa học, giá, giảm giá và ngày thanh toán; chỉ chủ đơn và Admin tải được.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-09 — Should/P2

- **Actor/mục tiêu:** Là Admin, tôi muốn xem lịch sử giao dịch và xuất Excel để đối soát.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Lọc theo trạng thái và phương thức (SePay, ví); xuất Excel đúng với kết quả đang lọc; số liệu khớp với Payment trong CSDL.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-PAY-10 — Should/P2

- **Actor/mục tiêu:** Là Admin, tôi muốn xem biểu đồ doanh thu để nắm tình hình kinh doanh.
- **Owner / lịch:** Phát *(tiếp quản theo `DEC-010`)* / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Biểu đồ Chart.js theo ngày, tuần, tháng; chỉ tính đơn đã thanh toán và trừ đơn đã hoàn tiền.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-PAY` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
