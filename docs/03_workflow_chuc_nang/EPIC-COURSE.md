# Workflow EPIC-COURSE Khóa học & Nội dung đào tạo

## Luồng chung

1. Giảng viên tạo draft và nội dung → kiểm owner/trạng thái/file/link → submit khi đủ chương/bài → Admin duyệt hoặc từ chối có lý do → publish/notify; học thử chỉ mở đúng lesson được gắn cờ.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-COURSE-01 — Must/P1

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn tạo và sửa khóa học (tên, mô tả, ảnh bìa, giá, danh mục) để mở bán.
- **Owner / lịch:** Nhi / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Chỉ chủ khóa mới sửa được; trạng thái mặc định là nháp; giá không âm; mỗi khóa thuộc đúng một danh mục.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-COURSE-02 — Must/P1

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn tổ chức chương và bài học, tải video, tài liệu hoặc gắn link YouTube, Drive.
- **Owner / lịch:** Nhi / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Sắp xếp được thứ tự chương và bài và lưu đúng thứ tự; chỉ nhận link hợp lệ hoặc tệp đúng định dạng và dung lượng cho phép; xóa chương hoặc bài có bước xác nhận.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-COURSE-03 — Must/P1

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn gửi khóa học đi duyệt khi đã hoàn thiện.
- **Owner / lịch:** Nhi / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Chỉ gửi được khi khóa có ít nhất 1 chương và 1 bài; trạng thái chuyển từ nháp sang chờ duyệt; trong lúc chờ duyệt không sửa được nội dung chính.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-COURSE-04 — Must/P1

- **Actor/mục tiêu:** Là Admin, tôi muốn duyệt hoặc từ chối khóa học để bảo đảm chất lượng.
- **Owner / lịch:** Nhi / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Từ chối bắt buộc nhập lý do; duyệt xong khóa hiện công khai trên trang chủ; giảng viên nhận thông báo kết quả; chỉ các chuyển trạng thái hợp lệ mới được chấp nhận.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-COURSE-05 — Must/P1

- **Actor/mục tiêu:** Là Học viên chưa mua, tôi muốn xem thử một số bài miễn phí để cân nhắc trước khi mua.
- **Owner / lịch:** Nhi / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Chỉ bài được giảng viên đánh dấu «xem thử» mới xem được; bài còn lại hiện nút mua; truy cập thẳng đường dẫn bài không xem thử khi chưa mua thì bị chặn.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-COURSE-06 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn đặt câu hỏi dưới mỗi bài học để được giảng viên giải đáp.
- **Owner / lịch:** Giang Anh *(app `community` theo `DEC-008`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Chỉ học viên đã mua và giảng viên chủ khóa được hỏi và trả lời; giảng viên đánh dấu câu hỏi đã giải quyết; có thông báo khi có câu trả lời.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-COURSE-07 — Could/P3

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn giao bài tập cho từng chương và chấm điểm, có AI nhận xét sơ bộ để tham khảo.
- **Owner / lịch:** Nhi / T4 (11/01–14/01, P3 sau P1/P2)
- **Điều kiện nghiệm thu:** Học viên nộp văn bản hoặc tệp trước hạn; giảng viên chấm điểm và nhận xét; nút «AI nhận xét sơ bộ» chỉ giảng viên thấy và chỉ là gợi ý, không tự chấm điểm.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-COURSE-08 — Could/P3

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn đặt lịch lớp học live để dạy trực tiếp cho học viên đã mua.
- **Owner / lịch:** Nhi / T4 (11/01–14/01, P3 sau P1/P2)
- **Điều kiện nghiệm thu:** Lịch gồm khóa, giờ bắt đầu, link Google Meet hoặc Zoom; chỉ học viên đã mua thấy lịch và nút «Tham gia»; email nhắc trước 30 phút bằng lệnh send_live_reminders chạy theo lịch.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-COURSE` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
