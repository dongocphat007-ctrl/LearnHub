# Workflow EPIC-LEARN Học tập & Theo dõi tiến độ

## Luồng chung

1. Học viên mở khóa/bài/quiz/note/review → kiểm enrollment/preview và ownership → ghi progress/attempt/note/review/plan → tính tiến độ từ service chung → trả kết quả hoặc chặn truy cập.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-LEARN-01 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn có trang «Khóa học của tôi» để vào học các khóa đã mua.
- **Owner / lịch:** Trang / T2 (bàn giao Enrollment 30/12)
- **Điều kiện nghiệm thu:** Enrollment được tạo khi đơn thanh toán xong; chỉ hiện khóa đã sở hữu; mỗi cặp học viên–khóa chỉ có một Enrollment.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-LEARN-02 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn xem bài, đánh dấu hoàn thành và theo dõi tiến độ phần trăm.
- **Owner / lịch:** Trang / T2 (bàn giao get_progress_percent 03/01)
- **Điều kiện nghiệm thu:** Player phát video hoặc hiển thị tài liệu; đánh dấu hoàn thành lưu LessonProgress; thanh tiến độ đúng với hàm get_progress_percent(user, course); học viên chưa mua không vào được bài (trừ bài xem thử).
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-LEARN-03 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn làm quiz sau bài học và xem kết quả để biết mình hiểu đến đâu.
- **Owner / lịch:** Trang / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Chấm điểm tự động; hiện đáp án đúng và giải thích sau khi nộp; mỗi lần làm lưu thành một QuizAttempt.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-LEARN-04 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn đánh giá sao và bình luận khóa học đã học.
- **Owner / lịch:** Giang Anh *(app `community` theo `DEC-008`)* / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Chỉ học viên đã mua được đánh giá; mỗi người một đánh giá cho mỗi khóa và được sửa lại; điểm trung bình cập nhật ngay.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-LEARN-05 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn lưu khóa học vào danh sách yêu thích để xem lại sau.
- **Owner / lịch:** Giang Anh *(app `community` theo `DEC-008`)* / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Thêm và bỏ yêu thích bằng một thao tác; trang yêu thích chỉ hiện khóa của mình; khóa đã mua hiển thị trạng thái «đã sở hữu».
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-LEARN-06 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn ghi chú tại đúng giây đang xem của video để ôn lại sau.
- **Owner / lịch:** Trang / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Bấm «Ghi chú» lưu nội dung cùng timestamp_seconds; bấm vào ghi chú thì video nhảy đến đúng mốc; xem được toàn bộ ghi chú theo từng khóa; chỉ thấy ghi chú của mình.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-LEARN-07 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn lập kế hoạch học cá nhân và được nhắc học để duy trì thói quen.
- **Owner / lịch:** Trang / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Chọn số buổi mỗi tuần và khung giờ; hiện lịch tuần; email nhắc học và nhắc khi sắp đứt streak gửi bằng lệnh chạy theo lịch; có thể tắt nhắc.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-LEARN` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
