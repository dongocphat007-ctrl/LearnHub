# Workflow EPIC-NOTI Thông báo

## Luồng chung

1. Event phát sinh hoặc user mở chuông → xác định recipient → tạo record qua service chung → gửi email best-effort/log → cập nhật read/unread; chỉ owner đọc notification.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-NOTI-01 — Should/P2

- **Actor/mục tiêu:** Là người dùng, tôi muốn nhận thông báo trong hệ thống để không bỏ lỡ sự kiện quan trọng.
- **Owner / lịch:** Phát / T2–T3 (bàn giao create_notification 03/01)
- **Điều kiện nghiệm thu:** Hàm create_notification(user, title, link) dùng chung; tạo thông báo khi thanh toán xong, khóa được duyệt hoặc từ chối, có bình luận mới, nhận huy hiệu; biểu tượng chuông hiện số chưa đọc; bấm vào thì đánh dấu đã đọc.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-NOTI-02 — Should/P2

- **Actor/mục tiêu:** Là người dùng, tôi muốn nhận email cho các sự kiện chính.
- **Owner / lịch:** Phát / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Gửi qua SMTP khi thanh toán thành công và khi khóa được duyệt; gửi email lỗi không làm hỏng giao dịch chính và được ghi log.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-NOTI` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
