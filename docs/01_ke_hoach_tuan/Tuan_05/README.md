> **[ĐÃ LƯU TRỮ — DEC-006 (27/12/2026)]:** Lịch 10 tuần ban đầu đã được rút gọn xuống còn **3 tuần còn lại** (`Week 2`: 28/12–03/01, `Week 3`: 04/01–10/01, `Week 4`: 11/01–17/01). Toàn bộ công việc của tuần này đã được gộp vào `Tuan_02/README.md` → `Tuan_04/README.md` và `Ke_hoach_10_tuan.md`. Không sử dụng file này để theo dõi deadline hiện tại.

# Tuần 05 LearnHub

**Thời gian:** 18/01–24/01/2027
**Mục tiêu:** AI quiz/chat, ưu đãi, thanh toán, ghi chú video

## Demo cuối tuần

Chatbot/AI quiz/voucher chạy; review scope và cắt P3 chưa làm.

## Phân công tuần

- Phát: chatbot, roadmap AI, quota/fallback.
- Nhi: AI quiz/summary, topic.
- Hiếu: voucher/scholarship, payment reconciliation.
- Trang: quiz/review/wishlist/video notes.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-AI-02 | EPIC-AI | Must / P1 | Phát | T4–5 | Là Học viên, tôi muốn hỏi chatbot để được tư vấn chọn khóa học phù hợp. Prompt hệ thống kèm danh sách khóa lấy từ CSDL; bot chỉ gợi ý khóa có thật trong hệ thống; lưu lịch sử hội thoại bằng JSONField; vượt giới hạn lượt thì hiện thông báo rõ ràng. |
| REQ-AI-03 | EPIC-AI | Must / P1 | Phát | T4–5 | Là Học viên, tôi muốn hỏi chatbot về trạng thái đơn hàng của mình. Chỉ trả dữ liệu đơn của chính người đang đăng nhập; yêu cầu tra đơn của người khác bị từ chối; người chưa đăng nhập được yêu cầu đăng nhập. |
| REQ-AI-04 | EPIC-AI | Should / P2 | Phát | T5–6 | Là Học viên, tôi muốn AI lập lộ trình học theo mục tiêu của mình để biết nên học gì trước. Form 4–5 câu hỏi (mục tiêu, trình độ, thời gian mỗi tuần); kết quả là danh sách khóa theo thứ tự và chỉ gồm khóa có trong CSDL; nút «Thêm tất cả vào giỏ» hoạt động đúng. |
| REQ-AI-06 | EPIC-AI | Must / P1 | Nhi | T5–6 | Là Giảng viên, tôi muốn AI sinh quiz và tóm tắt từ nội dung bài để tiết kiệm thời gian soạn. Nút «Tạo bằng AI» sinh 5 câu trắc nghiệm kèm đáp án đúng và đoạn tóm tắt; giảng viên chỉnh sửa được trước khi xuất bản; kết quả lưu vào CSDL, bấm lại không gọi AI lần nữa. |
| REQ-ORDER-03 | EPIC-ORDER | Must / P1 | Hiếu | T5 | Là Học viên, tôi muốn nhập mã voucher để được giảm giá. Voucher có phần trăm, mức giảm tối đa, hạn dùng và số lượt; mã hết hạn hoặc hết lượt bị từ chối kèm lý do; trừ lượt trong transaction.atomic() với select_for_update() nên không bị dùng vượt số lượt khi nhiều người dùng cùng lúc. |
| REQ-ORDER-04 | EPIC-ORDER | Must / P1 | Hiếu | T5 | Là Sinh viên, tôi muốn được giảm thêm khi dùng email .edu.vn. Email kết thúc bằng .edu.vn được cộng thêm mức giảm học bổng; email khác không được áp dụng; mức giảm tối đa theo cấu hình. |
| REQ-ORDER-05 | EPIC-ORDER | Should / P2 | Hiếu | T5–6 | Là Học viên, tôi muốn mua combo và săn flash sale có đồng hồ đếm ngược để tiết kiệm. Combo gồm nhiều khóa với giá ưu đãi; flash sale có thời gian bắt đầu và kết thúc; hết giờ giá tự trở về giá gốc; mọi nơi tính giá đều gọi hàm get_effective_price(course). |
| REQ-PAY-01 | EPIC-PAY | Must / P1 | Hiếu | T4–5 | Là Học viên, tôi muốn thanh toán đơn bằng chuyển khoản ngân hàng quét mã QR. Trang thanh toán hiện mã QR, số tài khoản, số tiền và nội dung chuyển khoản là mã đơn (chỉ chữ và số); hiện trạng thái chờ thanh toán và tự cập nhật khi đơn được xác nhận. |
| REQ-PAY-02 | EPIC-PAY | Must / P1 | Hiếu | T4–5 | Là hệ thống, tôi cần nhận webhook từ SePay để tự xác nhận đơn đã thanh toán. Endpoint webhook kiểm tra khóa API trong header, sai khóa thì từ chối; lưu mã giao dịch SePay để không xử lý trùng; tách mã đơn từ nội dung và so khớp số tiền; xử lý trong transaction.atomic() với select_for_update(); thành công thì cập nhật Payment, tạo Enrollment và bắn signal order_paid; lưu Payment.raw_response để đối soát. |
| REQ-PAY-03 | EPIC-PAY | Must / P1 | Hiếu | T5 | Là Admin, tôi muốn xử lý các giao dịch bị lệch để không mất tiền của học viên. Chuyển thiếu, chuyển thừa hoặc sai nội dung thì đơn không tự xác nhận mà vào trạng thái «cần đối soát»; Admin xem được danh sách này và xác nhận hoặc từ chối thủ công; mọi thao tác được ghi log. |
| REQ-PAY-04 | EPIC-PAY | Should / P2 | Hiếu | T5 | Là nhóm phát triển, chúng tôi muốn giả lập webhook khi demo để không phụ thuộc mạng và ngân hàng. Lệnh hoặc nút giả lập webhook chỉ bật khi DEBUG=True; khi tắt DEBUG thì không truy cập được; luồng giả lập đi qua cùng hàm xử lý với webhook thật. |
| REQ-LEARN-03 | EPIC-LEARN | Must / P1 | Trang | T4–5 | Là Học viên, tôi muốn làm quiz sau bài học và xem kết quả để biết mình hiểu đến đâu. Chấm điểm tự động; hiện đáp án đúng và giải thích sau khi nộp; mỗi lần làm lưu thành một QuizAttempt. |
| REQ-LEARN-04 | EPIC-LEARN | Must / P1 | Trang | T4–5 | Là Học viên, tôi muốn đánh giá sao và bình luận khóa học đã học. Chỉ học viên đã mua được đánh giá; mỗi người một đánh giá cho mỗi khóa và được sửa lại; điểm trung bình cập nhật ngay. |
| REQ-LEARN-05 | EPIC-LEARN | Must / P1 | Trang | T4–5 | Là Học viên, tôi muốn lưu khóa học vào danh sách yêu thích để xem lại sau. Thêm và bỏ yêu thích bằng một thao tác; trang yêu thích chỉ hiện khóa của mình; khóa đã mua hiển thị trạng thái «đã sở hữu». |
| REQ-LEARN-06 | EPIC-LEARN | Should / P2 | Trang | T5 | Là Học viên, tôi muốn ghi chú tại đúng giây đang xem của video để ôn lại sau. Bấm «Ghi chú» lưu nội dung cùng timestamp_seconds; bấm vào ghi chú thì video nhảy đến đúng mốc; xem được toàn bộ ghi chú theo từng khóa; chỉ thấy ghi chú của mình. |
| REQ-RADAR-01 | EPIC-RADAR | Should / P2 | Nhi | T2, T5–6 | Là Giảng viên, tôi muốn gắn chủ đề (topic) cho từng câu quiz để hệ thống biết câu đó kiểm tra phần kiến thức nào. Model Topic thuộc Course; Question.topic cho phép trống; khi AI sinh quiz thì tự gán topic cho từng câu; giảng viên sửa được topic trước khi xuất bản. |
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

