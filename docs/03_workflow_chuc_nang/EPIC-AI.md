# Workflow EPIC-AI Trợ lý AI & Học tập cá nhân hóa

## Luồng chung

1. Actor gửi input → xác thực role/ownership và chỉ lấy context cần thiết → quota/cache rồi gọi ask_ai → validate output, persist khi cần → trả kết quả hoặc fallback khi ngoài phạm vi/provider/quota lỗi.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-AI-01 — Must/P1

- **Actor/mục tiêu:** Là nhóm phát triển, chúng tôi cần một dịch vụ ask_ai dùng chung để mọi tính năng AI gọi qua cùng một cổng.
- **Owner / lịch:** Phát / T2–đầu T3 (bàn giao ask_ai 01/01)
- **Điều kiện nghiệm thu:** Hàm ask_ai(prompt, system=None) có giới hạn lượt gọi theo người dùng mỗi ngày, có cache kết quả; khi API lỗi hoặc hết hạn mức thì trả câu dự phòng thay vì báo lỗi hệ thống.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AI-02 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn hỏi chatbot để được tư vấn chọn khóa học phù hợp.
- **Owner / lịch:** Phát / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Prompt hệ thống kèm danh sách khóa lấy từ CSDL; bot chỉ gợi ý khóa có thật trong hệ thống; lưu lịch sử hội thoại bằng JSONField; vượt giới hạn lượt thì hiện thông báo rõ ràng.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AI-03 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn hỏi chatbot về trạng thái đơn hàng của mình.
- **Owner / lịch:** Phát / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Chỉ trả dữ liệu đơn của chính người đang đăng nhập; yêu cầu tra đơn của người khác bị từ chối; người chưa đăng nhập được yêu cầu đăng nhập.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AI-04 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn AI lập lộ trình học theo mục tiêu của mình để biết nên học gì trước.
- **Owner / lịch:** Phát / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Form 4–5 câu hỏi (mục tiêu, trình độ, thời gian mỗi tuần); kết quả là danh sách khóa theo thứ tự và chỉ gồm khóa có trong CSDL; nút «Thêm tất cả vào giỏ» hoạt động đúng.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AI-05 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn hỏi gia sư AI ngay trong bài học để hiểu nội dung bài đang xem.
- **Owner / lịch:** Phát / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Prompt gồm tiêu đề, mô tả và tóm tắt của bài đang xem; câu hỏi lạc đề được trả lời «ngoài phạm vi bài này»; dùng chung ask_ai và giới hạn lượt.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AI-06 — Must/P1

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn AI sinh quiz và tóm tắt từ nội dung bài để tiết kiệm thời gian soạn.
- **Owner / lịch:** Nhi / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Nút «Tạo bằng AI» sinh 5 câu trắc nghiệm kèm đáp án đúng và đoạn tóm tắt; giảng viên chỉnh sửa được trước khi xuất bản; kết quả lưu vào CSDL, bấm lại không gọi AI lần nữa.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AI-07 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn ôn bằng flashcard do AI sinh từ bài học, hiện lại theo lịch lặp ngắt quãng.
- **Owner / lịch:** Nhi / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** AI sinh 8–10 thẻ hỏi–đáp mỗi bài; mỗi thẻ có next_review_at; thẻ nhớ tốt thì khoảng cách hiện lại dài hơn, thẻ quên thì hiện sớm hơn; chỉ hiện thẻ đến hạn.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-AI-08 — Could/P3

- **Actor/mục tiêu:** Là Học viên, tôi muốn thấy khóa học liên quan và khóa đang hot để dễ khám phá.
- **Owner / lịch:** Phát / T4 (11/01–14/01, P3 sau P1/P2)
- **Điều kiện nghiệm thu:** Gợi ý theo cùng danh mục, thẻ và khóa đã mua; mục «Khóa học hot» xếp theo số học viên mới trong 30 ngày; không gợi ý khóa đã sở hữu.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-AI` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
