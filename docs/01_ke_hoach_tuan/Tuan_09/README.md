> **[ĐÃ LƯU TRỮ — DEC-006 (27/12/2026)]:** Lịch 10 tuần ban đầu đã được rút gọn xuống còn **3 tuần còn lại** (`Week 2`: 28/12–03/01, `Week 3`: 04/01–10/01, `Week 4`: 11/01–17/01). Toàn bộ công việc của tuần này đã được gộp vào `Tuan_02/README.md` → `Tuan_04/README.md` và `Ke_hoach_10_tuan.md`. Không sử dụng file này để theo dõi deadline hiện tại.

# Tuần 09 LearnHub

**Thời gian:** 15/02–21/02/2027
**Mục tiêu:** Hoàn thiện và đóng băng chức năng

## Demo cuối tuần

P1/P2 complete; P3 only if capacity; freeze on 21/02.

## Phân công tuần

- Phát recommendations/AI/Radar/deploy.
- Nhi assignments/live only after P1/P2; Radar/flashcard.
- Hiếu invoice/export/revenue/gift course if time.
- Trang smart refund/planner/Radar/test/report.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-COURSE-07 | EPIC-COURSE | Could / P3 | Nhi | T9 | Là Giảng viên, tôi muốn giao bài tập cho từng chương và chấm điểm, có AI nhận xét sơ bộ để tham khảo. Học viên nộp văn bản hoặc tệp trước hạn; giảng viên chấm điểm và nhận xét; nút «AI nhận xét sơ bộ» chỉ giảng viên thấy và chỉ là gợi ý, không tự chấm điểm. |
| REQ-COURSE-08 | EPIC-COURSE | Could / P3 | Nhi | T9 | Là Giảng viên, tôi muốn đặt lịch lớp học live để dạy trực tiếp cho học viên đã mua. Lịch gồm khóa, giờ bắt đầu, link Google Meet hoặc Zoom; chỉ học viên đã mua thấy lịch và nút «Tham gia»; email nhắc trước 30 phút bằng lệnh send_live_reminders chạy theo lịch. |
| REQ-AI-08 | EPIC-AI | Could / P3 | Phát | T9 | Là Học viên, tôi muốn thấy khóa học liên quan và khóa đang hot để dễ khám phá. Gợi ý theo cùng danh mục, thẻ và khóa đã mua; mục «Khóa học hot» xếp theo số học viên mới trong 30 ngày; không gợi ý khóa đã sở hữu. |
| REQ-ORDER-07 | EPIC-ORDER | Could / P3 | Hiếu | T9 | Là Học viên, tôi muốn tặng khóa học cho bạn qua email. Hệ thống gửi mã nhận quà đến email người nhận; người nhận đăng nhập và kích hoạt thì tạo Enrollment; mã chỉ dùng được một lần; mã chưa kích hoạt không cấp quyền học. |
| REQ-PAY-07 | EPIC-PAY | Should / P2 | Trang | T9 | Là Học viên, tôi muốn yêu cầu hoàn tiền khi khóa học không phù hợp. Chỉ hợp lệ khi trong 7 ngày kể từ lúc mua và tiến độ dưới 20%; hợp lệ thì gọi refund_to_wallet(order) của Hiếu rồi thu hồi quyền học; mỗi đơn hoàn tối đa một lần; không hợp lệ thì báo rõ lý do. |
| REQ-PAY-08 | EPIC-PAY | Should / P2 | Hiếu | T8–9 | Là Học viên, tôi muốn tải hóa đơn PDF cho đơn đã thanh toán. Chỉ đơn đã thanh toán mới xuất được; hóa đơn có mã đơn, khóa học, giá, giảm giá và ngày thanh toán; chỉ chủ đơn và Admin tải được. |
| REQ-PAY-09 | EPIC-PAY | Should / P2 | Hiếu | T8–9 | Là Admin, tôi muốn xem lịch sử giao dịch và xuất Excel để đối soát. Lọc theo trạng thái và phương thức (SePay, ví); xuất Excel đúng với kết quả đang lọc; số liệu khớp với Payment trong CSDL. |
| REQ-PAY-10 | EPIC-PAY | Should / P2 | Hiếu | T8–9 | Là Admin, tôi muốn xem biểu đồ doanh thu để nắm tình hình kinh doanh. Biểu đồ Chart.js theo ngày, tuần, tháng; chỉ tính đơn đã thanh toán và trừ đơn đã hoàn tiền. |
| REQ-LEARN-07 | EPIC-LEARN | Should / P2 | Trang | T8–9 | Là Học viên, tôi muốn lập kế hoạch học cá nhân và được nhắc học để duy trì thói quen. Chọn số buổi mỗi tuần và khung giờ; hiện lịch tuần; email nhắc học và nhắc khi sắp đứt streak gửi bằng lệnh chạy theo lịch; có thể tắt nhắc. |
| REQ-RADAR-04 | EPIC-RADAR | Should / P2 | Trang | T9 | Là Học viên, tôi muốn xem biểu đồ radar để biết mình yếu phần nào. Biểu đồ Chart.js loại radar theo topic; danh sách 3 vùng yếu nhất kèm bài học nên xem lại và số thẻ flashcard cần ôn; có nút «Ôn vùng yếu». |
| REQ-RADAR-05 | EPIC-RADAR | Should / P2 | Trang | T9 | Là Học viên, tôi muốn AI nhận xét kết quả radar để biết nên ôn gì trước. Chỉ gửi bảng điểm theo topic, không gửi thông tin cá nhân; AI trả 3–4 câu gợi ý thứ tự ôn và chỉ nhắc bài có trong CSDL; khi AI lỗi thì dùng kết quả dự phòng theo luật (liệt kê bài của topic yếu nhất). |
| REQ-RADAR-06 | EPIC-RADAR | Should / P2 | Nhi | T9 | Là Học viên, tôi muốn có quiz ôn đúng phần yếu để cải thiện nhanh. Hàm generate_review_quiz(user, topic) sinh 5 câu cho topic được chọn, ưu tiên câu chưa làm; lưu vào CSDL để không gọi lại; làm xong thì điểm topic trên radar cập nhật. |
| REQ-RADAR-07 | EPIC-RADAR | Could / P3 | Phát | T9 | Là Học viên, tôi muốn hỏi chatbot «mình đang yếu phần nào?» và nhận câu trả lời từ dữ liệu của mình. Chatbot gọi get_topic_mastery cho đúng người đang đăng nhập; chưa đủ dữ liệu thì nói rõ thay vì đoán. |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-UI-05 | EPIC-UI | Must / P1 | Trang | T9–10 | Là nhóm phát triển, chúng tôi cần kiểm thử toàn hệ thống và chuẩn bị báo cáo, demo. Có kịch bản test cho luồng chính; có bộ câu hỏi mẫu để test chatbot; có slide và kịch bản demo; mỗi người viết phần báo cáo module của mình. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |
| REQ-OPS-03 | EPIC-OPS | Should / P2 | Phát | T9–10 | Là nhóm phát triển, chúng tôi muốn triển khai thử trước ngày bảo vệ. Bản triển khai thử chạy được các luồng chính; khóa bí mật chỉ nằm trong biến môi trường; có video demo quay sẵn làm phương án dự phòng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

