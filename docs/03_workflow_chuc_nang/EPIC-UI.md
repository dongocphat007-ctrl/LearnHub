# Workflow EPIC-UI Giao diện chung, Tìm kiếm & Chất lượng

## Luồng chung

1. User mở/search/filter/chat ở desktop/mobile → validate query/state/viewport → render loading/result/empty/error đúng → keyboard/responsive và API state được giữ → thông báo lỗi thân thiện.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-UI-01 — Must/P1

- **Actor/mục tiêu:** Là người dùng, tôi muốn trang chủ, danh sách và chi tiết khóa học rõ ràng để dễ tìm và chọn khóa.
- **Owner / lịch:** Giang Anh *(tiếp nhận từ Trang ở T2 theo `DEC-008`)* / T1–T2 (khung xong T1, dữ liệu thật T2)
- **Điều kiện nghiệm thu:** Layout có sẵn được chuyển thành base.html và các template kế thừa; có trang chủ, danh sách và chi tiết khóa học; phân trang danh sách.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-UI-02 — Must/P1

- **Actor/mục tiêu:** Là người dùng, tôi muốn tìm khóa học theo từ khóa và lọc kết quả.
- **Owner / lịch:** Giang Anh *(theo `DEC-008`)* / T2 (28/12–03/01)
- **Điều kiện nghiệm thu:** Dùng full-text search PostgreSQL (SearchVector) trên tên và mô tả; lọc theo danh mục và mức giá; kết quả rỗng hiện thông báo thân thiện.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-UI-03 — Must/P1

- **Actor/mục tiêu:** Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại.
- **Owner / lịch:** Giang Anh *(phối hợp cả nhóm theo `DEC-008`)* / T1–T4 (xuyên suốt đến 17/01)
- **Điều kiện nghiệm thu:** Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-UI-04 — Must/P1

- **Actor/mục tiêu:** Là Học viên, tôi muốn có khung chat dễ dùng ở mọi trang để hỏi chatbot nhanh.
- **Owner / lịch:** Giang Anh *(theo `DEC-008`)* / T3 (04/01–10/01, nối `/chatbot/ask/` 06/01)
- **Điều kiện nghiệm thu:** Khung chat mở và đóng được, hiện lịch sử hội thoại, có trạng thái đang trả lời và hiện lỗi thân thiện khi AI không phản hồi.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-UI-05 — Must/P1

- **Actor/mục tiêu:** Là nhóm phát triển, chúng tôi cần kiểm thử toàn hệ thống và chuẩn bị báo cáo, demo.
- **Owner / lịch:** Giang Anh *(chủ trì, phối hợp Trang theo `DEC-008`)* / T4 (15/01–17/01 regression, báo cáo 4 người & demo)
- **Điều kiện nghiệm thu:** Có kịch bản test cho luồng chính; có bộ câu hỏi mẫu để test chatbot; có slide và kịch bản demo; mỗi người viết phần báo cáo module của mình.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-UI` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
