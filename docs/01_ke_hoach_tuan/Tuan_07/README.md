> **[ĐÃ LƯU TRỮ — DEC-006 (27/12/2026)]:** Lịch 10 tuần ban đầu đã được rút gọn xuống còn **3 tuần còn lại** (`Week 2`: 28/12–03/01, `Week 3`: 04/01–10/01, `Week 4`: 11/01–17/01). Toàn bộ công việc của tuần này đã được gộp vào `Tuan_02/README.md` → `Tuan_04/README.md` và `Ke_hoach_10_tuan.md`. Không sử dụng file này để theo dõi deadline hiện tại.

# Tuần 07 LearnHub

**Thời gian:** 01/02–07/02/2027
**Mục tiêu:** Tết: việc nhẹ; ví, flashcard và gamification

## Demo cuối tuần

Demo wallet/flashcard/leaderboard; ưu tiên task nhẹ 01–03/02.

## Phân công tuần

- Phát: shared fixes, start tutor AI if dependencies ready.
- Nhi: flashcard/lecturer income.
- Hiếu: wallet top-up/pay idempotency.
- Trang: leaderboard/gamification and bug fixes.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-INSTR-01 | EPIC-INSTR | Should / P2 | Nhi | T7–8 | Là Giảng viên, tôi muốn xem thống kê theo từng khóa để biết hiệu quả giảng dạy. Hiện số học viên, doanh thu và điểm đánh giá trung bình của từng khóa; chỉ thấy khóa của mình. |
| REQ-INSTR-02 | EPIC-INSTR | Should / P2 | Nhi | T7–8 | Là hệ thống, tôi cần ghi nhận thu nhập cho giảng viên khi có đơn được thanh toán. Khi nhận signal order_paid thì ghi InstructorEarning bằng 70% doanh thu; một đơn chỉ ghi một lần dù signal bị gọi lặp; đơn được hoàn tiền thì khoản thu nhập tương ứng bị thu hồi. |
| REQ-INSTR-03 | EPIC-INSTR | Should / P2 | Nhi | T7–8 | Là Giảng viên, tôi muốn yêu cầu rút tiền để nhận thu nhập của mình. Không cho rút quá số dư khả dụng; yêu cầu có trạng thái chờ, đã duyệt, từ chối; Admin duyệt hoặc từ chối kèm lý do; số dư được trừ đúng một lần. |
| REQ-AI-05 | EPIC-AI | Should / P2 | Phát | T7–8 | Là Học viên, tôi muốn hỏi gia sư AI ngay trong bài học để hiểu nội dung bài đang xem. Prompt gồm tiêu đề, mô tả và tóm tắt của bài đang xem; câu hỏi lạc đề được trả lời «ngoài phạm vi bài này»; dùng chung ask_ai và giới hạn lượt. |
| REQ-AI-07 | EPIC-AI | Should / P2 | Nhi | T6–7 | Là Học viên, tôi muốn ôn bằng flashcard do AI sinh từ bài học, hiện lại theo lịch lặp ngắt quãng. AI sinh 8–10 thẻ hỏi–đáp mỗi bài; mỗi thẻ có next_review_at; thẻ nhớ tốt thì khoảng cách hiện lại dài hơn, thẻ quên thì hiện sớm hơn; chỉ hiện thẻ đến hạn. |
| REQ-ORDER-06 | EPIC-ORDER | Should / P2 | Hiếu | T7–8 | Là Học viên, tôi muốn giới thiệu bạn bè để cả hai cùng nhận voucher. Mỗi user có một mã giới thiệu; bạn mới đăng ký bằng mã và mua đơn đầu tiên thì cả hai nhận voucher; chặn tự giới thiệu và nhiều tài khoản lạm dụng. |
| REQ-PAY-05 | EPIC-PAY | Should / P2 | Hiếu | T6–7 | Là Học viên, tôi muốn nạp tiền vào ví LearnHub bằng chuyển khoản. Mỗi lần nạp có mã nạp riêng, nội dung dạng NAP + mã; webhook khớp mã và số tiền thì cộng số dư; mỗi giao dịch chỉ cộng một lần; mọi biến động ghi vào WalletTransaction. |
| REQ-PAY-06 | EPIC-PAY | Should / P2 | Hiếu | T6–7 | Là Học viên, tôi muốn trả đơn bằng số dư ví để thanh toán nhanh. Chỉ cho trả khi đủ số dư; trừ ví và hoàn tất đơn trong cùng một transaction; số dư không bao giờ âm. |
| REQ-GAMI-01 | EPIC-GAMI | Should / P2 | Trang | T6–7 | Là Học viên, tôi muốn nhận XP và lên cấp khi học để có động lực. Cộng XP khi hoàn thành bài hoặc quiz; mỗi bài hoặc quiz chỉ cộng XP một lần; cấp độ tính theo ngưỡng XP cố định, hiển thị ở hồ sơ. |
| REQ-GAMI-02 | EPIC-GAMI | Should / P2 | Trang | T6–7 | Là Học viên, tôi muốn có huy hiệu và chuỗi ngày học (streak) kèm heatmap. Huy hiệu cấp khi đạt điều kiện và kích hoạt thông báo; streak tăng khi học trong ngày và về 0 nếu bỏ một ngày; heatmap hiện số hoạt động theo ngày. |
| REQ-GAMI-03 | EPIC-GAMI | Should / P2 | Trang | T6–7 | Là Học viên, tôi muốn xem bảng xếp hạng theo tuần để so với người khác. Xếp theo XP kiếm được trong tuần; bắt đầu lại mỗi tuần; chỉ hiện tên hiển thị và ảnh đại diện, không lộ email. |
| REQ-GAMI-04 | EPIC-GAMI | Should / P2 | Trang | T7–8 | Là Học viên, tôi muốn nhận chứng chỉ PDF có mã QR khi hoàn thành khóa để chứng minh kết quả. Chỉ xuất khi tiến độ đạt 100%; mỗi Enrollment chỉ một chứng chỉ; QR dẫn tới trang công khai /certificates/verify/<mã>/ hiện tên, khóa học, ngày cấp; mã không tồn tại thì báo «không hợp lệ». |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

