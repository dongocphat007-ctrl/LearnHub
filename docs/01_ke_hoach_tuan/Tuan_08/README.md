> **[ĐÃ LƯU TRỮ — DEC-006 (27/12/2026)]:** Lịch 10 tuần ban đầu đã được rút gọn xuống còn **3 tuần còn lại** (`Week 2`: 28/12–03/01, `Week 3`: 04/01–10/01, `Week 4`: 11/01–17/01). Toàn bộ công việc của tuần này đã được gộp vào `Tuan_02/README.md` → `Tuan_04/README.md` và `Ke_hoach_10_tuan.md`. Không sử dụng file này để theo dõi deadline hiện tại.

# Tuần 08 LearnHub

**Thời gian:** 08/02–14/02/2027
**Mục tiêu:** Tutor AI, QR certificate, referral, lecturer income

## Demo cuối tuần

Certificate QR; lecturer dashboard/payout; refund_to_wallet handed over by 14/02.

## Phân công tuần

- Phát: tutor AI scoped to lesson, recommendations.
- Nhi: instructor earning/payout dashboard.
- Hiếu: refund_to_wallet contract, referrals, invoice/reconciliation.
- Trang: certificate/planner/refund integration.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-INSTR-01 | EPIC-INSTR | Should / P2 | Nhi | T7–8 | Là Giảng viên, tôi muốn xem thống kê theo từng khóa để biết hiệu quả giảng dạy. Hiện số học viên, doanh thu và điểm đánh giá trung bình của từng khóa; chỉ thấy khóa của mình. |
| REQ-INSTR-02 | EPIC-INSTR | Should / P2 | Nhi | T7–8 | Là hệ thống, tôi cần ghi nhận thu nhập cho giảng viên khi có đơn được thanh toán. Khi nhận signal order_paid thì ghi InstructorEarning bằng 70% doanh thu; một đơn chỉ ghi một lần dù signal bị gọi lặp; đơn được hoàn tiền thì khoản thu nhập tương ứng bị thu hồi. |
| REQ-INSTR-03 | EPIC-INSTR | Should / P2 | Nhi | T7–8 | Là Giảng viên, tôi muốn yêu cầu rút tiền để nhận thu nhập của mình. Không cho rút quá số dư khả dụng; yêu cầu có trạng thái chờ, đã duyệt, từ chối; Admin duyệt hoặc từ chối kèm lý do; số dư được trừ đúng một lần. |
| REQ-AI-05 | EPIC-AI | Should / P2 | Phát | T7–8 | Là Học viên, tôi muốn hỏi gia sư AI ngay trong bài học để hiểu nội dung bài đang xem. Prompt gồm tiêu đề, mô tả và tóm tắt của bài đang xem; câu hỏi lạc đề được trả lời «ngoài phạm vi bài này»; dùng chung ask_ai và giới hạn lượt. |
| REQ-ORDER-06 | EPIC-ORDER | Should / P2 | Hiếu | T7–8 | Là Học viên, tôi muốn giới thiệu bạn bè để cả hai cùng nhận voucher. Mỗi user có một mã giới thiệu; bạn mới đăng ký bằng mã và mua đơn đầu tiên thì cả hai nhận voucher; chặn tự giới thiệu và nhiều tài khoản lạm dụng. |
| REQ-PAY-08 | EPIC-PAY | Should / P2 | Hiếu | T8–9 | Là Học viên, tôi muốn tải hóa đơn PDF cho đơn đã thanh toán. Chỉ đơn đã thanh toán mới xuất được; hóa đơn có mã đơn, khóa học, giá, giảm giá và ngày thanh toán; chỉ chủ đơn và Admin tải được. |
| REQ-PAY-09 | EPIC-PAY | Should / P2 | Hiếu | T8–9 | Là Admin, tôi muốn xem lịch sử giao dịch và xuất Excel để đối soát. Lọc theo trạng thái và phương thức (SePay, ví); xuất Excel đúng với kết quả đang lọc; số liệu khớp với Payment trong CSDL. |
| REQ-PAY-10 | EPIC-PAY | Should / P2 | Hiếu | T8–9 | Là Admin, tôi muốn xem biểu đồ doanh thu để nắm tình hình kinh doanh. Biểu đồ Chart.js theo ngày, tuần, tháng; chỉ tính đơn đã thanh toán và trừ đơn đã hoàn tiền. |
| REQ-LEARN-07 | EPIC-LEARN | Should / P2 | Trang | T8–9 | Là Học viên, tôi muốn lập kế hoạch học cá nhân và được nhắc học để duy trì thói quen. Chọn số buổi mỗi tuần và khung giờ; hiện lịch tuần; email nhắc học và nhắc khi sắp đứt streak gửi bằng lệnh chạy theo lịch; có thể tắt nhắc. |
| REQ-GAMI-04 | EPIC-GAMI | Should / P2 | Trang | T7–8 | Là Học viên, tôi muốn nhận chứng chỉ PDF có mã QR khi hoàn thành khóa để chứng minh kết quả. Chỉ xuất khi tiến độ đạt 100%; mỗi Enrollment chỉ một chứng chỉ; QR dẫn tới trang công khai /certificates/verify/<mã>/ hiện tên, khóa học, ngày cấp; mã không tồn tại thì báo «không hợp lệ». |
| REQ-RADAR-03 | EPIC-RADAR | Should / P2 | Trang | T8 | Là Học viên, tôi muốn hệ thống tính mức nắm vững của tôi theo từng chủ đề. Hàm get_topic_mastery(user, course) trả điểm 0–100 cho từng topic, gộp tỉ lệ đúng quiz (ưu tiên lần làm gần đây) và mức nhớ flashcard; topic có dưới 3 câu trả lời hiện «chưa đủ dữ liệu», không tính điểm. |
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-OPS-02 | EPIC-OPS | Must / P1 | Phát | T1–9 | Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo. Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

