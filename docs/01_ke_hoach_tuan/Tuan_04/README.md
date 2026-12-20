# Tuần 04 LearnHub

**Thời gian:** 11/01–17/01/2027
**Mục tiêu:** Duyệt khóa, học thử, learning và payment đầu

## Demo cuối tuần

Duyệt khóa; thanh toán thử cấp enrollment; học viên mở bài hợp lệ.

## Phân công tuần

- Phát: chatbot tư vấn/trạng thái đơn; notification service bản đầu.
- Nhi: submit/approve/reject/free preview.
- Hiếu: payment gateway theo DEC-001, callback/webhook, signal order_paid bản tạm.
- Trang: my courses/player/progress/quiz/review/wishlist/chat UI.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-COURSE-01 | EPIC-COURSE | Must / P1 | Nhi | T2–4 | Là Giảng viên, tôi muốn tạo và sửa khóa học (tên, mô tả, ảnh bìa, giá, danh mục) để mở bán. Chỉ chủ khóa mới sửa được; trạng thái mặc định là nháp; giá không âm; mỗi khóa thuộc đúng một danh mục. |
| REQ-COURSE-02 | EPIC-COURSE | Must / P1 | Nhi | T2–4 | Là Giảng viên, tôi muốn tổ chức chương và bài học, tải video, tài liệu hoặc gắn link YouTube, Drive. Sắp xếp được thứ tự chương và bài và lưu đúng thứ tự; chỉ nhận link hợp lệ hoặc tệp đúng định dạng và dung lượng cho phép; xóa chương hoặc bài có bước xác nhận. |
| REQ-COURSE-03 | EPIC-COURSE | Must / P1 | Nhi | T4 | Là Giảng viên, tôi muốn gửi khóa học đi duyệt khi đã hoàn thiện. Chỉ gửi được khi khóa có ít nhất 1 chương và 1 bài; trạng thái chuyển từ nháp sang chờ duyệt; trong lúc chờ duyệt không sửa được nội dung chính. |
| REQ-COURSE-04 | EPIC-COURSE | Must / P1 | Nhi | T4 | Là Admin, tôi muốn duyệt hoặc từ chối khóa học để bảo đảm chất lượng. Từ chối bắt buộc nhập lý do; duyệt xong khóa hiện công khai trên trang chủ; giảng viên nhận thông báo kết quả; chỉ các chuyển trạng thái hợp lệ mới được chấp nhận. |
| REQ-COURSE-05 | EPIC-COURSE | Must / P1 | Nhi | T4 | Là Học viên chưa mua, tôi muốn xem thử một số bài miễn phí để cân nhắc trước khi mua. Chỉ bài được giảng viên đánh dấu «xem thử» mới xem được; bài còn lại hiện nút mua; truy cập thẳng đường dẫn bài không xem thử khi chưa mua thì bị chặn. |
| REQ-AI-02 | EPIC-AI | Must / P1 | Phát | T4–5 | Là Học viên, tôi muốn hỏi chatbot để được tư vấn chọn khóa học phù hợp. Prompt hệ thống kèm danh sách khóa lấy từ CSDL; bot chỉ gợi ý khóa có thật trong hệ thống; lưu lịch sử hội thoại bằng JSONField; vượt giới hạn lượt thì hiện thông báo rõ ràng. |
| REQ-AI-03 | EPIC-AI | Must / P1 | Phát | T4–5 | Là Học viên, tôi muốn hỏi chatbot về trạng thái đơn hàng của mình. Chỉ trả dữ liệu đơn của chính người đang đăng nhập; yêu cầu tra đơn của người khác bị từ chối; người chưa đăng nhập được yêu cầu đăng nhập. |
| REQ-ORDER-01 | EPIC-ORDER | Must / P1 | Hiếu | T2–4 | Là Học viên, tôi muốn thêm, xóa và cập nhật giỏ hàng để chọn khóa muốn mua. Chặn thêm khóa đã sở hữu; không thêm trùng một khóa hai lần; tổng tiền cập nhật ngay khi thay đổi giỏ. |
| REQ-ORDER-02 | EPIC-ORDER | Must / P1 | Hiếu | T2–4 | Là Học viên, tôi muốn đặt hàng và xem lại lịch sử đơn. Đơn lưu giá tại thời điểm mua; mã đơn dạng LH20261219001 chỉ gồm chữ và số; đơn chưa thanh toán sau 30 phút tự hết hạn; lịch sử chỉ hiện đơn của chính mình. |
| REQ-PAY-01 | EPIC-PAY | Must / P1 | Hiếu | T4–5 | Là Học viên, tôi muốn thanh toán đơn bằng chuyển khoản ngân hàng quét mã QR. Trang thanh toán hiện mã QR, số tài khoản, số tiền và nội dung chuyển khoản là mã đơn (chỉ chữ và số); hiện trạng thái chờ thanh toán và tự cập nhật khi đơn được xác nhận. |
| REQ-PAY-02 | EPIC-PAY | Must / P1 | Hiếu | T4–5 | Là hệ thống, tôi cần nhận webhook từ SePay để tự xác nhận đơn đã thanh toán. Endpoint webhook kiểm tra khóa API trong header, sai khóa thì từ chối; lưu mã giao dịch SePay để không xử lý trùng; tách mã đơn từ nội dung và so khớp số tiền; xử lý trong transaction.atomic() với select_for_update(); thành công thì cập nhật Payment, tạo Enrollment và bắn signal order_paid; lưu Payment.raw_response để đối soát. |
| REQ-LEARN-01 | EPIC-LEARN | Must / P1 | Trang | T2–4 | Là Học viên, tôi muốn có trang «Khóa học của tôi» để vào học các khóa đã mua. Enrollment được tạo khi đơn thanh toán xong; chỉ hiện khóa đã sở hữu; mỗi cặp học viên–khóa chỉ có một Enrollment. |
| REQ-LEARN-02 | EPIC-LEARN | Must / P1 | Trang | T2–4 | Là Học viên, tôi muốn xem bài, đánh dấu hoàn thành và theo dõi tiến độ phần trăm. Player phát video hoặc hiển thị tài liệu; đánh dấu hoàn thành lưu LessonProgress; thanh tiến độ đúng với hàm get_progress_percent(user, course); học viên chưa mua không vào được bài (trừ bài xem thử). |
| REQ-LEARN-03 | EPIC-LEARN | Must / P1 | Trang | T4–5 | Là Học viên, tôi muốn làm quiz sau bài học và xem kết quả để biết mình hiểu đến đâu. Chấm điểm tự động; hiện đáp án đúng và giải thích sau khi nộp; mỗi lần làm lưu thành một QuizAttempt. |
| REQ-LEARN-04 | EPIC-LEARN | Must / P1 | Trang | T4–5 | Là Học viên, tôi muốn đánh giá sao và bình luận khóa học đã học. Chỉ học viên đã mua được đánh giá; mỗi người một đánh giá cho mỗi khóa và được sửa lại; điểm trung bình cập nhật ngay. |
| REQ-LEARN-05 | EPIC-LEARN | Must / P1 | Trang | T4–5 | Là Học viên, tôi muốn lưu khóa học vào danh sách yêu thích để xem lại sau. Thêm và bỏ yêu thích bằng một thao tác; trang yêu thích chỉ hiện khóa của mình; khóa đã mua hiển thị trạng thái «đã sở hữu». |
| REQ-RADAR-02 | EPIC-RADAR | Should / P2 | Trang | T2, T4–5 | Là hệ thống, tôi cần lưu chi tiết từng câu học viên đã trả lời để tính mức nắm vững. Model QuizAttempt và AttemptAnswer lưu câu hỏi, đáp án chọn, đúng hay sai và thời điểm; được chốt trong ERD cuối T2. |
| REQ-NOTI-01 | EPIC-NOTI | Should / P2 | Phát | T4–6 | Là người dùng, tôi muốn nhận thông báo trong hệ thống để không bỏ lỡ sự kiện quan trọng. Hàm create_notification(user, title, link) dùng chung; tạo thông báo khi thanh toán xong, khóa được duyệt hoặc từ chối, có bình luận mới, nhận huy hiệu; biểu tượng chuông hiện số chưa đọc; bấm vào thì đánh dấu đã đọc. |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-UI-04 | EPIC-UI | Must / P1 | Trang | T4–5 | Là Học viên, tôi muốn có khung chat dễ dùng ở mọi trang để hỏi chatbot nhanh. Khung chat mở và đóng được, hiện lịch sử hội thoại, có trạng thái đang trả lời và hiện lỗi thân thiện khi AI không phản hồi. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

