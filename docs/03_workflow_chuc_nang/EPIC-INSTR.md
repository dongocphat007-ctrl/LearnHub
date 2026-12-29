# Workflow EPIC-INSTR Dashboard & Thu nhập giảng viên

## Luồng chung

1. Giảng viên xem số liệu/yêu cầu payout → scope theo khóa của chính giảng viên → tính earning từ order_paid idempotently → kiểm số dư và duyệt/từ chối trong transaction → hiển thị trạng thái.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-INSTR-01 — Should/P2

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn xem thống kê theo từng khóa để biết hiệu quả giảng dạy.
- **Owner / lịch:** Giang Anh *(app `lecturer` theo `DEC-008`)* / T4 (11/01–13/01)
- **Điều kiện nghiệm thu:** Hiện số học viên, doanh thu và điểm đánh giá trung bình của từng khóa; chỉ thấy khóa của mình.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-INSTR-02 — Should/P2

- **Actor/mục tiêu:** Là hệ thống, tôi cần ghi nhận thu nhập cho giảng viên khi có đơn được thanh toán.
- **Owner / lịch:** Giang Anh *(app `lecturer` theo `DEC-008`)* / T4 (11/01–13/01)
- **Điều kiện nghiệm thu:** Khi nhận signal order_paid thì ghi InstructorEarning bằng 70% doanh thu; một đơn chỉ ghi một lần dù signal bị gọi lặp; đơn được hoàn tiền thì khoản thu nhập tương ứng bị thu hồi.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-INSTR-03 — Should/P2

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn yêu cầu rút tiền để nhận thu nhập của mình.
- **Owner / lịch:** Giang Anh *(app `lecturer` theo `DEC-008`)* / T4 (11/01–13/01)
- **Điều kiện nghiệm thu:** Không cho rút quá số dư khả dụng; yêu cầu có trạng thái chờ, đã duyệt, từ chối; Admin duyệt hoặc từ chối kèm lý do; số dư được trừ đúng một lần.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-INSTR` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
