# Workflow EPIC-RADAR Radar kiến thức (Knowledge Gap Radar)

## Luồng chung

1. Giảng viên gắn topic hoặc học viên mở radar/quiz ôn → kiểm owner và ngưỡng dữ liệu → tính mastery từ attempt/flashcard → chọn vùng yếu/nội dung thật → AI chỉ nhận điểm topic; fallback luật khi lỗi.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-RADAR-01 — Should/P2

- **Actor/mục tiêu:** Là Giảng viên, tôi muốn gắn chủ đề (topic) cho từng câu quiz để hệ thống biết câu đó kiểm tra phần kiến thức nào.
- **Owner / lịch:** Nhi / T1–T3 (model xong T1, AI gán topic T3)
- **Điều kiện nghiệm thu:** Model Topic thuộc Course; Question.topic cho phép trống; khi AI sinh quiz thì tự gán topic cho từng câu; giảng viên sửa được topic trước khi xuất bản.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-RADAR-02 — Should/P2

- **Actor/mục tiêu:** Là hệ thống, tôi cần lưu chi tiết từng câu học viên đã trả lời để tính mức nắm vững.
- **Owner / lịch:** Trang / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Model QuizAttempt và AttemptAnswer lưu câu hỏi, đáp án chọn, đúng hay sai và thời điểm; được chốt trong ERD cuối T2.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-RADAR-03 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn hệ thống tính mức nắm vững của tôi theo từng chủ đề.
- **Owner / lịch:** Trang / T3–T4 (bàn giao get_topic_mastery 09/01)
- **Điều kiện nghiệm thu:** Hàm get_topic_mastery(user, course) trả điểm 0–100 cho từng topic, gộp tỉ lệ đúng quiz (ưu tiên lần làm gần đây) và mức nhớ flashcard; topic có dưới 3 câu trả lời hiện «chưa đủ dữ liệu», không tính điểm.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-RADAR-04 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn xem biểu đồ radar để biết mình yếu phần nào.
- **Owner / lịch:** Trang / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Biểu đồ Chart.js loại radar theo topic; danh sách 3 vùng yếu nhất kèm bài học nên xem lại và số thẻ flashcard cần ôn; có nút «Ôn vùng yếu».
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-RADAR-05 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn AI nhận xét kết quả radar để biết nên ôn gì trước.
- **Owner / lịch:** Trang / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Chỉ gửi bảng điểm theo topic, không gửi thông tin cá nhân; AI trả 3–4 câu gợi ý thứ tự ôn và chỉ nhắc bài có trong CSDL; khi AI lỗi thì dùng kết quả dự phòng theo luật (liệt kê bài của topic yếu nhất).
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-RADAR-06 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn có quiz ôn đúng phần yếu để cải thiện nhanh.
- **Owner / lịch:** Nhi / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Hàm generate_review_quiz(user, topic) sinh 5 câu cho topic được chọn, ưu tiên câu chưa làm; lưu vào CSDL để không gọi lại; làm xong thì điểm topic trên radar cập nhật.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-RADAR-07 — Could/P3

- **Actor/mục tiêu:** Là Học viên, tôi muốn hỏi chatbot «mình đang yếu phần nào?» và nhận câu trả lời từ dữ liệu của mình.
- **Owner / lịch:** Phát / T4 (11/01–14/01)
- **Điều kiện nghiệm thu:** Chatbot gọi get_topic_mastery cho đúng người đang đăng nhập; chưa đủ dữ liệu thì nói rõ thay vì đoán.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-RADAR` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
