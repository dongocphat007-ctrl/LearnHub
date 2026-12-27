> **[ĐÃ LƯU TRỮ — DEC-006 (27/12/2026)]:** Lịch 10 tuần ban đầu đã được rút gọn xuống còn **3 tuần còn lại** (`Week 2`: 28/12–03/01, `Week 3`: 04/01–10/01, `Week 4`: 11/01–17/01). Toàn bộ công việc của tuần này đã được gộp vào `Tuan_02/README.md` → `Tuan_04/README.md` và `Ke_hoach_10_tuan.md`. Không sử dụng file này để theo dõi deadline hiện tại.

# Tuần 06 LearnHub

**Thời gian:** 25/01–31/01/2027
**Mục tiêu:** Lộ trình AI, notifications, Q&A, flashcard, gamification

## Demo cuối tuần

Notifications/Q&A/flashcard và XP/badge bản đầu.

## Phân công tuần

- Phát: roadmap/notifications/email.
- Nhi: Q&A, flashcard, lecturer dashboard.
- Hiếu: combo/flash sale, wallet base.
- Trang: XP/level/badge/streak/heatmap.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-COURSE-06 | EPIC-COURSE | Should / P2 | Nhi | T6 | Là Học viên, tôi muốn đặt câu hỏi dưới mỗi bài học để được giảng viên giải đáp. Chỉ học viên đã mua và giảng viên chủ khóa được hỏi và trả lời; giảng viên đánh dấu câu hỏi đã giải quyết; có thông báo khi có câu trả lời. |
| REQ-AI-04 | EPIC-AI | Should / P2 | Phát | T5–6 | Là Học viên, tôi muốn AI lập lộ trình học theo mục tiêu của mình để biết nên học gì trước. Form 4–5 câu hỏi (mục tiêu, trình độ, thời gian mỗi tuần); kết quả là danh sách khóa theo thứ tự và chỉ gồm khóa có trong CSDL; nút «Thêm tất cả vào giỏ» hoạt động đúng. |
| REQ-AI-06 | EPIC-AI | Must / P1 | Nhi | T5–6 | Là Giảng viên, tôi muốn AI sinh quiz và tóm tắt từ nội dung bài để tiết kiệm thời gian soạn. Nút «Tạo bằng AI» sinh 5 câu trắc nghiệm kèm đáp án đúng và đoạn tóm tắt; giảng viên chỉnh sửa được trước khi xuất bản; kết quả lưu vào CSDL, bấm lại không gọi AI lần nữa. |
| REQ-AI-07 | EPIC-AI | Should / P2 | Nhi | T6–7 | Là Học viên, tôi muốn ôn bằng flashcard do AI sinh từ bài học, hiện lại theo lịch lặp ngắt quãng. AI sinh 8–10 thẻ hỏi–đáp mỗi bài; mỗi thẻ có next_review_at; thẻ nhớ tốt thì khoảng cách hiện lại dài hơn, thẻ quên thì hiện sớm hơn; chỉ hiện thẻ đến hạn. |
| REQ-ORDER-05 | EPIC-ORDER | Should / P2 | Hiếu | T5–6 | Là Học viên, tôi muốn mua combo và săn flash sale có đồng hồ đếm ngược để tiết kiệm. Combo gồm nhiều khóa với giá ưu đãi; flash sale có thời gian bắt đầu và kết thúc; hết giờ giá tự trở về giá gốc; mọi nơi tính giá đều gọi hàm get_effective_price(course). |
| REQ-PAY-05 | EPIC-PAY | Should / P2 | Hiếu | T6–7 | Là Học viên, tôi muốn nạp tiền vào ví LearnHub bằng chuyển khoản. Mỗi lần nạp có mã nạp riêng, nội dung dạng NAP + mã; webhook khớp mã và số tiền thì cộng số dư; mỗi giao dịch chỉ cộng một lần; mọi biến động ghi vào WalletTransaction. |
| REQ-PAY-06 | EPIC-PAY | Should / P2 | Hiếu | T6–7 | Là Học viên, tôi muốn trả đơn bằng số dư ví để thanh toán nhanh. Chỉ cho trả khi đủ số dư; trừ ví và hoàn tất đơn trong cùng một transaction; số dư không bao giờ âm. |
| REQ-GAMI-01 | EPIC-GAMI | Should / P2 | Trang | T6–7 | Là Học viên, tôi muốn nhận XP và lên cấp khi học để có động lực. Cộng XP khi hoàn thành bài hoặc quiz; mỗi bài hoặc quiz chỉ cộng XP một lần; cấp độ tính theo ngưỡng XP cố định, hiển thị ở hồ sơ. |
| REQ-GAMI-02 | EPIC-GAMI | Should / P2 | Trang | T6–7 | Là Học viên, tôi muốn có huy hiệu và chuỗi ngày học (streak) kèm heatmap. Huy hiệu cấp khi đạt điều kiện và kích hoạt thông báo; streak tăng khi học trong ngày và về 0 nếu bỏ một ngày; heatmap hiện số hoạt động theo ngày. |
| REQ-GAMI-03 | EPIC-GAMI | Should / P2 | Trang | T6–7 | Là Học viên, tôi muốn xem bảng xếp hạng theo tuần để so với người khác. Xếp theo XP kiếm được trong tuần; bắt đầu lại mỗi tuần; chỉ hiện tên hiển thị và ảnh đại diện, không lộ email. |
| REQ-RADAR-01 | EPIC-RADAR | Should / P2 | Nhi | T2, T5–6 | Là Giảng viên, tôi muốn gắn chủ đề (topic) cho từng câu quiz để hệ thống biết câu đó kiểm tra phần kiến thức nào. Model Topic thuộc Course; Question.topic cho phép trống; khi AI sinh quiz thì tự gán topic cho từng câu; giảng viên sửa được topic trước khi xuất bản. |
| REQ-NOTI-01 | EPIC-NOTI | Should / P2 | Phát | T4–6 | Là người dùng, tôi muốn nhận thông báo trong hệ thống để không bỏ lỡ sự kiện quan trọng. Hàm create_notification(user, title, link) dùng chung; tạo thông báo khi thanh toán xong, khóa được duyệt hoặc từ chối, có bình luận mới, nhận huy hiệu; biểu tượng chuông hiện số chưa đọc; bấm vào thì đánh dấu đã đọc. |
| REQ-NOTI-02 | EPIC-NOTI | Should / P2 | Phát | T6 | Là người dùng, tôi muốn nhận email cho các sự kiện chính. Gửi qua SMTP khi thanh toán thành công và khi khóa được duyệt; gửi email lỗi không làm hỏng giao dịch chính và được ghi log. |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

