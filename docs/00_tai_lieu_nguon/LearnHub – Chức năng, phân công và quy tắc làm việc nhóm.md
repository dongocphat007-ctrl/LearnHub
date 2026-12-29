# LearnHub – Chức năng, phân công và quy tắc làm việc nhóm

Nhóm 4 người (**Đỗ Ngọc Phát, Nguyễn Thị Yến Nhi, Huỳnh Thị Kim Trang, Giang Anh**) · Công nghệ: Django + PostgreSQL 16 · Nhóm trưởng: Đỗ Ngọc Phát · Đề tài: Nhóm B – Đào tạo trực tuyến thương mại. Người học mua khóa học, giảng viên cung cấp nội dung, nền tảng kinh doanh khóa học.

> **Lưu ý cập nhật hiện hành (`DEC-006`, `DEC-008`, `DEC-010` — ngày `29/12/2026`):** File này là tài liệu phân công gốc 10 tuần ban đầu. Theo quyết định nhóm mới nhất:
> 1. Bổ sung **Giang Anh** phụ trách `ui`, `community` (Review, Wishlist, Q&A), `gamification` (XP, Huy hiệu, Streak, Leaderboard), `lecturer` (Dashboard GV 70%, Payout) & QA/Báo cáo (`DEC-008`).
> 2. Thành viên cũ **Nguyễn Phan Minh Hiếu** rút khỏi nhóm từ `29/12/2026`; nhóm trưởng **Đỗ Ngọc Phát** trực tiếp tiếp quản toàn bộ `orders` & `payments` (`DEC-010`).
> 3. Lộ trình thực thi hiện hành là **3 tuần nước rút (`Week 2`–`Week 4`, kết thúc `17/01/2027`)** — tra cứu bản chuẩn tại [`docs/01_ke_hoach_tuan/Ke_hoach_3_tuan_con_lai.md`](../01_ke_hoach_tuan/Ke_hoach_3_tuan_con_lai.md) và [`docs/04_quy_trinh_nhom/Ma_tran_phan_cong.md`](../04_quy_trinh_nhom/Ma_tran_phan_cong.md).

## 1. Tổng quan

LearnHub là website bán và học khóa học trực tuyến, có 3 vai trò: **Admin**, **Giảng viên**, **Học viên**. Điểm nhấn: chatbot AI, lộ trình học cá nhân hóa, thanh toán đa phương thức (VNPay, MoMo, VietQR, ví nội bộ), gamification và chứng chỉ có mã QR xác thực.

**Giả định (chỉnh lại nếu khác):** thời lượng 10 tuần (từ thứ Hai 21/12/2026 đến Chủ nhật 28/02/2027, đã tính ngày nghỉ Tết Dương lịch và Tết Nguyên Đán); layout giao diện đã có sẵn; AI gọi qua API (Gemini hoặc OpenAI); thanh toán dùng môi trường sandbox; CSDL PostgreSQL cho cả phát triển và triển khai.

## 2. Danh sách chức năng tổng hợp

Ưu tiên: **P1** bắt buộc, **P2** nên có, **P3** tùy chọn.

| # | Chức năng | Loại | Phụ trách | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | Đăng ký, đăng nhập, quên mật khẩu, phân quyền 3 vai trò | Cốt lõi | Phát | P1 |
| 2 | Hồ sơ người dùng, quản lý user (Admin) | Cốt lõi | Phát | P1 |
| 3 | Chatbot AI: tư vấn khóa học, hỏi đáp, hỗ trợ đơn hàng | Nổi bật | Phát | P1 |
| 4 | Lộ trình học cá nhân hóa bằng AI | Nổi bật | Phát | P2 |
| 5 | Thông báo (email và trong hệ thống) | Cốt lõi | Phát | P2 |
| 6 | Danh mục, khóa học, chương, bài học, upload | Cốt lõi | Nhi | P1 |
| 7 | Duyệt khóa học (Admin), học thử miễn phí | Cốt lõi | Nhi | P1 |
| 8 | AI sinh quiz và tóm tắt bài học | Nổi bật | Nhi | P1 |
| 9 | Dashboard giảng viên, ví thu nhập, yêu cầu rút tiền | Nổi bật | Giang Anh | P2 |
| 10 | Hỏi đáp (Q&A) dưới mỗi bài học | Cốt lõi | Giang Anh | P2 |
| 11 | Giỏ hàng, đặt hàng, lịch sử đơn | Cốt lõi | Phát | P1 |
| 12 | Thanh toán SePay, VietQR | Cốt lõi | Phát | P1 |
| 13 | Voucher, học bổng sinh viên `.edu.vn` | Cốt lõi | Phát | P1 |
| 14 | Ví LearnHub (nạp tiền, thanh toán, nhận hoàn tiền) | Nổi bật | Phát | P2 |
| 15 | Hóa đơn PDF, đối soát giao dịch, dashboard doanh thu (Admin) | Nổi bật | Phát | P2 |
| 16 | Trang học bài, tiến độ %, đánh dấu hoàn thành | Cốt lõi | Trang | P1 |
| 17 | Làm quiz (Trang); đánh giá, bình luận & wishlist (Giang Anh) | Cốt lõi | Trang / Giang Anh | P1 |
| 18 | XP, cấp độ, huy hiệu, streak, bảng xếp hạng | Nổi bật | Giang Anh | P2 |
| 19 | Chứng chỉ PDF có mã QR xác thực | Nổi bật | Trang | P2 |
| 20 | Hoàn tiền thông minh (kiểm tra tiến độ học) | Nổi bật | Trang | P2 |
| 21 | Tích hợp layout, giao diện chat, responsive, kiểm thử, báo cáo | Cốt lõi | Giang Anh / Trang | P1 |
| 22 | Đăng nhập bằng Google (OAuth) | Cốt lõi | Phát | P2 |
| 23 | Gia sư AI trong bài học: hỏi đáp theo nội dung bài đang học | Nổi bật | Phát | P2 |
| 24 | Gợi ý khóa học liên quan và mục khóa học hot | Nổi bật | Phát | P3 |
| 25 | Flashcard AI sinh từ bài học, ôn tập lặp lại ngắt quãng | Nổi bật | Nhi | P2 |
| 26 | Bài tập nộp bài, giảng viên chấm, AI nhận xét gợi ý | Nổi bật | Nhi | P3 |
| 27 | Lớp học live: đặt lịch, link buổi học, email nhắc lịch | Nổi bật | Nhi | P3 |
| 28 | Combo khóa học và flash sale có đồng hồ đếm ngược | Nổi bật | Phát | P2 |
| 29 | Giới thiệu bạn bè: mã giới thiệu, cả hai nhận voucher | Nổi bật | Phát | P2 |
| 30 | Tặng khóa học cho bạn qua email | Nổi bật | Phát | P3 |
| 31 | Ghi chú theo mốc thời gian video | Nổi bật | Trang | P2 |
| 32 | Kế hoạch học cá nhân và email nhắc học | Nổi bật | Trang | P2 |

**Ngoài danh sách (P3), chỉ làm khi mọi việc P1 và P2 đã xong:** chế độ tối (dark mode), đa ngôn ngữ Việt/Anh, đăng nhập hai lớp (2FA), PWA cài lên điện thoại, bảng xếp hạng giảng viên.

**Cân bằng khối lượng:** mỗi người 8 chức năng, gồm cả chức năng cốt lõi và ít nhất 4 chức năng nổi bật. Phát có thêm việc quản lý, review và triển khai; Trang có thêm kiểm thử và báo cáo.

## 3. Phân công chi tiết từng người

### 3.1 Đỗ Ngọc Phát – Nhóm trưởng

**App phụ trách:** `accounts`, `chatbot`, `notifications`, `core`

| Chức năng | Việc cần làm | Thời gian |
| --- | --- | --- |
| Tài khoản và phân quyền | Custom User có trường `role` (admin, instructor, student); đăng ký bằng email; quên và đặt lại mật khẩu qua email; decorator `role_required`; trang 403 và 404 | T1–2 (21/12–03/01) |
| Đăng nhập bằng Google | Dùng `django-allauth` cấu hình Google OAuth; liên kết tài khoản Google với User có sẵn theo email; vai trò mặc định là học viên | T3 (04/01–10/01) |
| Hồ sơ, quản lý user | Xem và sửa hồ sơ, đổi avatar; Admin khóa hoặc mở khóa tài khoản, đổi vai trò, tìm kiếm user | T3 (04/01–10/01) |
| Chatbot AI | API `/chatbot/ask/`; prompt hệ thống kèm danh sách khóa học lấy từ DB; tư vấn khóa học và hỏi đáp; tra cứu trạng thái đơn hàng của chính user đang đăng nhập; lưu lịch sử hội thoại bằng `JSONField`; giới hạn lượt hỏi mỗi ngày | T4–5 (11/01–24/01) |
| Lộ trình học bằng AI | Form 4–5 câu hỏi (mục tiêu, trình độ, thời gian mỗi tuần); AI trả về danh sách khóa theo thứ tự, chỉ chọn khóa có trong DB; nút «Thêm tất cả vào giỏ» | T5–6 (18/01–31/01) |
| Thông báo | Model `Notification`; tạo thông báo khi thanh toán xong, khóa được duyệt, có bình luận mới, nhận huy hiệu; gửi email qua SMTP; biểu tượng chuông | T6 (25/01–31/01) |
| Gia sư AI trong bài học | Ô chat nằm trong trang học bài; prompt gồm tiêu đề, mô tả và tóm tắt của bài đang xem; chỉ trả lời trong phạm vi bài, lạc đề thì báo «ngoài phạm vi bài này»; dùng chung `ask_ai` và giới hạn lượt | T7–8 (01/02–14/02, tuần Tết làm nhẹ) |
| Gợi ý khóa học liên quan | Gợi ý theo cùng danh mục, thẻ (tag) và theo khóa học viên đã mua; mục «Khóa học hot» theo số học viên mới trong 30 ngày (truy vấn tổng hợp trên PostgreSQL) | T9 (15/02–21/02) |
| Quản lý chung | Tạo repo, cấu trúc project, cấu hình PostgreSQL và `docker-compose.yml`, `requirements.txt`, `.env.example`; review và merge PR; xử lý xung đột migration; triển khai thử | T1–10 (21/12–28/02) |

**Phải bàn giao cho người khác:** `core/ai_service.py` với hàm `ask_ai(prompt, system=None)` có giới hạn lượt và cache (hạn cuối T3); `role_required` (T2); `create_notification(user, title, link)` (T4).

**Phụ thuộc:** signal `order_paid` từ Hiếu (T5) để gửi thông báo thanh toán.

### 3.2 Nguyễn Thị Yến Nhi

**App phụ trách:** `courses` (gồm quiz), phần giảng viên

| Chức năng | Việc cần làm | Thời gian |
| --- | --- | --- |
| Khóa học | Model Category, Course, Section, Lesson; CRUD khóa học cho giảng viên; upload video (hoặc link YouTube/Drive) và tài liệu; sắp xếp thứ tự chương và bài; ảnh bìa, giá, trạng thái (nháp, chờ duyệt, đã duyệt) | T2–4 (28/12–17/01) |
| Duyệt khóa và học thử | Admin duyệt hoặc từ chối kèm lý do; giảng viên đánh dấu bài «xem thử» cho người chưa mua | T4 (11/01–17/01) |
| AI sinh quiz và tóm tắt | Model Quiz, Question, Choice; nút «Tạo bằng AI» sinh 5 câu trắc nghiệm và đoạn tóm tắt từ nội dung bài; giảng viên chỉnh sửa trước khi xuất bản; lưu vào DB để không gọi lại | T5–6 (18/01–31/01) |
| Hỏi đáp dưới bài học | Học viên đặt câu hỏi, giảng viên trả lời, đánh dấu đã giải quyết | T6 (25/01–31/01) |
| Flashcard AI | AI sinh 8–10 thẻ hỏi–đáp từ mỗi bài; học viên ôn tập theo kiểu lặp lại ngắt quãng (thẻ nhớ tốt thì hiện thưa hơn); lưu `next_review_at` cho từng thẻ | T6–7 (25/01–07/02) |
| Dashboard và ví thu nhập | Thống kê theo khóa (số học viên, doanh thu, điểm đánh giá); model `InstructorEarning` ghi nhận 70% doanh thu khi đơn đã thanh toán; model `PayoutRequest` cho yêu cầu rút tiền, Admin duyệt | T7–8 (01/02–14/02, tuần Tết làm nhẹ) |
| Bài tập và AI nhận xét | Giảng viên giao bài tập cho từng chương; học viên nộp văn bản hoặc file; giảng viên chấm điểm; nút «AI nhận xét sơ bộ» gợi ý ưu và nhược điểm để giảng viên tham khảo | T9 (15/02–21/02) |
| Lớp học live | Model `LiveSession` (khóa, giờ bắt đầu, link Google Meet hoặc Zoom); giảng viên đặt lịch; học viên đã mua thấy lịch và nút «Tham gia»; email nhắc trước 30 phút bằng lệnh `manage.py send_live_reminders` chạy theo lịch | T9 (15/02–21/02) |

**Phải bàn giao:** model Course, Lesson, Quiz (chốt cuối T2) cho Hiếu và Trang; hàm `get_published_courses()` cho chatbot của Phát (T3).

**Phụ thuộc:** `ai_service` từ Phát (T3); signal `order_paid` từ Hiếu (T5) để ghi nhận thu nhập.

### 3.3 Phân hệ Đơn hàng & Thanh toán — Đỗ Ngọc Phát tiếp quản *(theo `DEC-010`, trước đó Nguyễn Phan Minh Hiếu khởi tạo Tuần 1)*

**App phụ trách:** `orders`, `payments`

| Chức năng | Việc cần làm | Thời gian |
| --- | --- | --- |
| Giỏ hàng và đơn hàng | Model Cart, CartItem, Order, OrderItem; thêm, xóa, cập nhật giỏ; tạo đơn và lưu giá tại thời điểm mua; mã đơn dạng `LH20261219001`; chặn mua trùng khóa đã sở hữu; lịch sử đơn | T2–4 (28/12–17/01) |
| Thanh toán | VNPay sandbox (tạo URL, Return URL, IPN kiểm tra chữ ký); MoMo sandbox; VietQR (hiện mã QR và nội dung chuyển khoản, Admin xác nhận thủ công); lưu `Payment.raw_response` để đối soát; xử lý IPN không trùng lặp bằng `transaction.atomic()` kết hợp `select_for_update()` của PostgreSQL; khi đơn thanh toán xong thì tạo `Enrollment` và bắn signal `order_paid` | T4–5 (11/01–24/01) |
| Voucher và học bổng | Model Voucher (phần trăm, mức giảm tối đa, hạn dùng, số lượt); áp mã ở giỏ hàng; trừ lượt dùng trong transaction có khóa dòng để không bị dùng vượt số lượt; giảm thêm cho email `.edu.vn` | T5 (18/01–24/01) |
| Combo và flash sale | Model Combo (nhiều khóa, giá ưu đãi) và FlashSale (khóa, giá, thời gian bắt đầu và kết thúc); đồng hồ đếm ngược trên trang khóa học; mọi nơi tính giá đều gọi một hàm `get_effective_price(course)` | T5–6 (18/01–31/01) |
| Ví LearnHub | Model Wallet, WalletTransaction; nạp tiền qua VNPay hoặc MoMo; thanh toán đơn bằng ví; hàm `refund_to_wallet(order)` cho Trang gọi | T6–7 (25/01–07/02), hàm hoàn tiền xong trước 14/02 |
| Giới thiệu bạn bè | Mỗi user có mã giới thiệu; bạn mới đăng ký bằng mã và mua đơn đầu tiên thì cả hai nhận voucher; chống tự giới thiệu và lạm dụng nhiều tài khoản | T7–8 (01/02–14/02, tuần Tết làm nhẹ) |
| Hóa đơn, đối soát, doanh thu | Xuất hóa đơn PDF; trang lịch sử giao dịch; Admin lọc theo trạng thái và phương thức, xuất Excel; biểu đồ doanh thu bằng Chart.js | T8–9 (08/02–21/02) |
| Tặng khóa học | Mua khóa cho người khác bằng email; hệ thống gửi mã nhận quà, người nhận đăng nhập và kích hoạt để tạo `Enrollment` | T9 (15/02–21/02) |

**Phải bàn giao:** signal `order_paid` (bản tạm từ T4, hoàn chỉnh T5); `refund_to_wallet` (T8, 14/02).

**Phụ thuộc:** Course từ Nhi (T2); Enrollment từ Trang (T2).

### 3.4 Huỳnh Thị Kim Trang

**App phụ trách:** `learning` (gồm Enrollment, tiến độ, gamification, chứng chỉ), giao diện chung

| Chức năng | Việc cần làm | Thời gian |
| --- | --- | --- |
| Tích hợp layout và giao diện chung | Chuyển layout có sẵn thành `base.html`, static files, các template kế thừa; trang chủ, danh sách và chi tiết khóa học; tìm kiếm bằng full-text search của PostgreSQL (`SearchVector`) kèm bộ lọc; responsive | T1–3 (21/12–10/01) |
| Học bài và tiến độ | Model Enrollment, LessonProgress; trang «Khóa học của tôi»; player bài học; đánh dấu hoàn thành; thanh tiến độ; hàm `get_progress_percent(user, course)` | T2–4 (28/12–17/01) |
| Quiz, đánh giá, wishlist | Học viên làm quiz và xem kết quả; đánh giá sao kèm bình luận; danh sách yêu thích | T4–5 (11/01–24/01) |
| Ghi chú theo mốc thời gian video | Học viên bấm «Ghi chú» tại giây hiện tại của video, nội dung lưu cùng `timestamp_seconds`; bấm vào ghi chú thì video nhảy đến đúng mốc; xem toàn bộ ghi chú theo từng khóa | T5 (18/01–24/01) |
| Gamification | XP khi hoàn thành bài hoặc quiz, cấp độ, huy hiệu, streak kèm heatmap, bảng xếp hạng theo tuần | T6–7 (25/01–07/02) |
| Chứng chỉ QR | Hoàn thành 100% thì xuất PDF kèm mã QR dẫn đến trang công khai `/certificates/verify/<mã>/` | T7–8 (01/02–14/02, tuần Tết làm nhẹ) |
| Kế hoạch học cá nhân | Học viên chọn số buổi mỗi tuần và khung giờ học; hiện lịch tuần; email nhắc học và nhắc khi sắp đứt streak (lệnh chạy theo lịch) | T8–9 (08/02–21/02) |
| Hoàn tiền thông minh | Form yêu cầu hoàn tiền; điều kiện: trong 7 ngày kể từ lúc mua và tiến độ dưới 20%; hợp lệ thì gọi `refund_to_wallet` của Hiếu và thu hồi quyền học | T9 (15/02–21/02) |
| Kiểm thử và báo cáo | Kịch bản test toàn hệ thống; test chatbot bằng bộ câu hỏi mẫu; slide và kịch bản demo | T9–10 (15/02–28/02) |

**Phải bàn giao:** model Enrollment (chốt cuối T2) cho Hiếu và Nhi; `get_progress_percent` (T4).

**Phụ thuộc:** Course, Lesson, Quiz từ Nhi (T2); `refund_to_wallet` từ Hiếu (T8, 14/02).

## 4. Mốc tiến độ 10 tuần (21/12/2026 – 28/02/2027)

| Tuần | Ngày | Mục tiêu chung | Cuối tuần phải demo được |
| --- | --- | --- | --- |
| 1 | 21/12 – 27/12 | Khởi động: repo, cấu trúc app, cấu hình PostgreSQL, gắn layout vào `base.html`, họp chốt ERD | Cả nhóm chạy được project trên PostgreSQL, trang chủ dùng layout mới |
| 2 | 28/12 – 03/01 (nghỉ Tết Dương lịch 01–03/01) | Chốt model nền tảng: User, Course, Enrollment, Order | Đăng ký, đăng nhập; tạo khóa học trong Admin |
| 3 | 04/01 – 10/01 | CRUD khóa học, giỏ hàng, `ai_service`, đăng nhập Google | Giảng viên tạo khóa; học viên đăng nhập bằng Google, xem khóa và thêm vào giỏ |
| 4 | 11/01 – 17/01 | Thanh toán đầu tiên và trang học bài | Mua bằng VNPay sandbox rồi vào học được |
| 5 | 18/01 – 24/01 | AI và ưu đãi | Chatbot tư vấn, quiz AI, voucher, MoMo và VietQR, combo và flash sale, ghi chú theo mốc video. Cuối tuần họp rà lại, cắt các việc P3 chưa kịp |
| 6 | 25/01 – 31/01 | Chức năng nổi bật đợt 1 | Lộ trình AI, thông báo, hỏi đáp dưới bài, bản đầu của XP và huy hiệu, ví và flashcard AI |
| 7 | 01/02 – 07/02 (nghỉ Tết từ 04/02, chỉ làm nhẹ 01–03/02) | Hoàn thiện ví, flashcard AI, gamification | Nạp tiền và trả đơn bằng ví, flashcard ôn tập được, bảng xếp hạng |
| 8 | 08/02 – 14/02 (nghỉ Tết 08–10/02, làm 11–14/02) | Chức năng nổi bật đợt 2 | Gia sư AI, chứng chỉ QR, giới thiệu bạn bè, dashboard giảng viên và ví thu nhập |
| 9 | 15/02 – 21/02 | Hoàn tiền và các chức năng còn lại | Hoàn tiền, kế hoạch học, bài tập AI, lớp live, tặng khóa, gợi ý khóa học, hóa đơn PDF, doanh thu. Đóng băng chức năng cuối tuần này |
| 10 | 22/02 – 28/02 | Kiểm thử và đóng gói | Báo cáo, slide, tổng duyệt demo; chỉ sửa lỗi |

## 5. Điểm giao nhau giữa các thành viên

| Thành phần | Người cung cấp | Người dùng | Hạn chốt |
| --- | --- | --- | --- |
| Model Course, Lesson, Quiz | Nhi | Hiếu, Trang | Cuối T2 (03/01) |
| Model Enrollment | Trang | Hiếu, Nhi | Cuối T2 (03/01) |
| `role_required` | Phát | Cả nhóm | Cuối T2 (03/01) |
| `ask_ai()` trong `core/ai_service.py` | Phát | Nhi, chatbot | Cuối T3 (10/01) |
| `create_notification()` | Phát | Cả nhóm | Cuối T4 (17/01) |
| `get_progress_percent()` | Trang | Chatbot, hoàn tiền | Cuối T4 (17/01) |
| Signal `order_paid` | Hiếu | Nhi, Phát, Trang | Cuối T5 (24/01) |
| `refund_to_wallet()` | Hiếu | Trang | Cuối T8 (14/02) |

Muốn đổi tên hàm hoặc cấu trúc model ở bảng trên thì phải báo cả nhóm và tạo issue trước khi sửa.

## 6. Rủi ro

| Rủi ro | Mức | Cách giảm |
| --- | --- | --- |
| API AI hết quota hoặc chậm | Cao | Giới hạn lượt mỗi user, lưu kết quả vào DB, có câu trả lời dự phòng khi lỗi |
| Cổng thanh toán sandbox lỗi hoặc khó tích hợp | Cao | Làm VietQR sớm làm phương án dự phòng; lưu log phản hồi; quay sẵn video demo |
| Xung đột migration | Cao | Làm theo mục 8.6 |
| Nghỉ Tết làm mất thời gian ở tuần 7 và 8 | Cao | Tết Nguyên Đán mùng 1 là 06/02/2027, nghỉ 04–10/02 nên tuần 7 chỉ còn 3 ngày, tuần 8 còn 4 ngày; việc nặng đặt ở tuần 5–6 và 9, hai tuần Tết chỉ làm việc nhẹ. Nếu nhóm nghỉ lâu hơn thì dời lịch từ tuần 7 |
| Quá tải ở tuần 6 và tuần 9 vì nhiều chức năng | Cao | Làm theo thứ tự P1, P2, P3; họp rà lại cuối tuần 5 (24/01) và cắt việc P3 chưa bắt đầu; mỗi người chỉ giữ tối đa 2 việc đang mở |
| Máy mỗi người chạy PostgreSQL khác phiên bản | Trung bình | Dùng `docker-compose.yml` cố định PostgreSQL 16; không dùng tính năng riêng của phiên bản khác |
| Một thành viên chậm tiến độ | Trung bình | Backup chéo (Phát với Trang, Nhi với Hiếu); báo vướng mắc sớm |
| Mở rộng phạm vi | Trung bình | Chỉ làm P3 khi P1 và P2 xong; đóng băng chức năng cuối tuần 9 (21/02) |
| Lộ API key lên GitHub | Cao | Dùng `.env`; lỡ commit thì thu hồi key ngay |

## 7. Quy tắc làm việc nhóm

- **Họp:** 2 buổi mỗi tuần, khoảng 20 phút. Đầu tuần chốt việc, giữa hoặc cuối tuần demo nội bộ.
- **Cập nhật hằng ngày:** nhắn 3 dòng vào nhóm chat: hôm qua làm gì, hôm nay làm gì, đang vướng gì.
- **Báo vướng mắc:** kẹt quá 1 ngày thì phải báo, không tự giữ.
- **Giao việc:** mỗi việc là 1 issue trên GitHub, có người phụ trách và hạn. Không nhận thêm việc ngoài danh sách khi chưa báo nhóm trưởng.
- **Ngôn ngữ:** giao diện tiếng Việt; code, tên biến, tên model và commit viết tiếng Anh.
- **Chuẩn code:** theo PEP 8, dùng `black` và `flake8`; view gọn, logic nghiệp vụ đặt trong `services.py`; không viết cứng khóa bí mật hay URL cổng thanh toán.
- **Hoàn thành một việc (Definition of Done):** chạy được và đã tự test; `python manage.py check` không lỗi; có migration nếu đổi model; PR được ít nhất 1 người review; cập nhật README nếu đổi cách chạy.
- **Backup chéo:** Phát và Trang hiểu code của nhau; Nhi và Hiếu hiểu code của nhau, để một người vắng vẫn có người tiếp quản.
- **Báo cáo:** mỗi người viết phần module của mình (T9, 15–21/02), nhóm trưởng tổng hợp.
- **Góp ý:** nhận xét nhằm vào code, không vào người. Quyết định lớn bàn ở buổi họp; khi không thống nhất thì nhóm trưởng chốt.

## 8. Quy tắc làm việc trên GitHub

### 8.1 Thiết lập

- Phát tạo repo `learnhub` (private) và thêm 3 thành viên với quyền Write.
- Hai nhánh chính: `main` (bản ổn định để demo) và `develop` (nhánh tích hợp).
- Bật branch protection cho cả hai: cấm push trực tiếp, bắt buộc PR, cần ít nhất 1 approve, không tự duyệt PR của mình, các góp ý phải được giải quyết trước khi merge.
- `.gitignore` cho Django: `venv/`, `__pycache__/`, `media/`, `staticfiles/`, `.env`, `*.sqlite3`. Commit `.env.example` (có `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`) và `requirements.txt` (có `psycopg2-binary`).
- Thêm `docker-compose.yml` chạy PostgreSQL 16 để mọi người dùng cùng phiên bản: `docker compose up -d db`. Máy không dùng Docker thì cài PostgreSQL 16 trực tiếp và tạo database `learnhub`.
- Tạo file `CODEOWNERS` để tự gán reviewer theo thư mục (thay bằng tên GitHub thật của từng người): `/accounts/ /chatbot/ /notifications/ /core/` cho Phát; `/courses/` cho Nhi; `/orders/ /payments/` cho Hiếu; `/learning/ /templates/ /static/` cho Trang.

### 8.2 Đặt tên nhánh

| Loại | Mẫu | Ví dụ |
| --- | --- | --- |
| Chức năng mới | `feature/<app>-<mô-tả>` | `feature/orders-cart` |
| Sửa lỗi | `fix/<app>-<mô-tả>` | `fix/payments-vnpay-hash` |
| Tài liệu | `docs/<mô-tả>` | `docs/readme-setup` |
| Sửa khẩn trên main | `hotfix/<mô-tả>` | `hotfix/login-500` |

Tên chữ thường, nối bằng dấu gạch ngang. Mỗi nhánh sống tối đa khoảng 3–4 ngày, merge xong thì xóa.

### 8.3 Quy tắc commit (Conventional Commits)

Mẫu: `type(scope): mô tả ngắn`. Các type: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`.

Ví dụ: `feat(orders): add cart add and remove`, `fix(payments): verify vnpay secure hash`, `docs: update setup guide`.

Mỗi commit chỉ làm 1 việc, không commit code đang lỗi, không commit file thừa (log, ảnh tạm, DB).

### 8.4 Quy trình cho mỗi việc

```bash
git switch develop
git pull origin develop
git switch -c feature/orders-cart
# code và tự test
git add <các file đã sửa>
git commit -m 'feat(orders): add cart add and remove'
git fetch origin
git merge origin/develop     # lấy code mới nhất về nhánh của mình
git push -u origin feature/orders-cart
# mở Pull Request vào develop
```

Nếu đã quen `rebase` thì dùng `git rebase origin/develop` thay cho `merge`, nhưng chỉ rebase nhánh của riêng mình, không rebase nhánh đã có người khác dùng.

### 8.5 Pull Request

- PR luôn nhắm vào `develop`. Tiêu đề theo quy tắc commit.
- Mô tả gồm: làm gì, cách kiểm tra, ảnh chụp màn hình nếu có giao diện, liên kết issue bằng `Closes #id`.
- PR nhỏ (khoảng dưới 400 dòng), mỗi PR một chức năng.
- Trước khi mở PR: project chạy được, `python manage.py check` không lỗi, `python manage.py makemigrations --check` sạch, không còn `print` debug, không có khóa bí mật.
- Reviewer phản hồi trong vòng 24 giờ. Merge bằng **Squash and merge**. Người tạo PR không tự merge khi chưa có approve.
- Cuối mỗi tuần Phát merge `develop` vào `main` và gắn tag `v0.<số tuần>`.

### 8.6 Quy tắc riêng cho Django

- Chỉ tạo và sửa migration của app mình phụ trách. Không sửa hoặc xóa migration đã merge.
- Luôn `git pull` trước khi chạy `makemigrations`. Nếu hai migration bị xung đột, người merge sau cập nhật nhánh, xóa migration của mình rồi tạo lại.
- Thêm thư viện mới thì cập nhật `requirements.txt` ngay trong PR và báo nhóm.
- Mỗi người dùng database `learnhub` riêng trên máy mình, không dùng chung một database. Dữ liệu mẫu dùng fixture hoặc lệnh `python manage.py seed_demo` để mọi người có cùng dữ liệu. Không commit file dump hay dữ liệu thật.
- Khi trừ lượt voucher, số dư ví hoặc xử lý IPN thanh toán, dùng `select_for_update()` bên trong `transaction.atomic()` để tránh xử lý trùng.
- Cột dữ liệu linh hoạt (lịch sử chat, phản hồi của cổng thanh toán) dùng `JSONField`; tìm kiếm khóa học dùng full-text search của `django.contrib.postgres`.
- Mọi khóa bí mật nằm trong `.env`. Lỡ commit lên GitHub thì báo ngay và đổi hoặc thu hồi khóa, vì xóa file đi vẫn còn trong lịch sử.

### 8.7 Issues và bảng theo dõi

- Mỗi việc một issue, có người phụ trách (assignee) và milestone theo tuần (Week 1 đến Week 8).
- Nhãn: `module:accounts`, `module:courses`, `module:orders`, `module:payments`, `module:learning`, `module:chatbot`; `priority:P1`, `priority:P2`, `priority:P3`; `type:feature`, `type:bug`.
- Dùng GitHub Projects với các cột Todo, In progress, In review, Done; kéo thẻ khi đổi trạng thái.
- Báo lỗi cần ghi: các bước tái hiện, kết quả mong đợi, kết quả thực tế, ảnh chụp màn hình.

## 9. Việc cần làm ngay trong tuần 1 (21–27/12/2026)

- [ ] Phát: tạo repo, bật branch protection, thêm `.gitignore`, `.env.example`, `docker-compose.yml` (PostgreSQL 16), khung project cùng các app rỗng, README hướng dẫn chạy
- [ ] Phát: tạo milestone, nhãn, bảng Projects và issue cho toàn bộ chức năng ở mục 2
- [ ] Cả nhóm: clone repo, chạy `docker compose up -d db` và `python manage.py migrate`, chạy được project, tạo nhánh thử và PR thử
- [ ] Nhi, Hiếu, Trang: họp 1 buổi chốt ERD, đặc biệt Course, Enrollment, Order
- [ ] Trang: gắn layout có sẵn vào `base.html`
