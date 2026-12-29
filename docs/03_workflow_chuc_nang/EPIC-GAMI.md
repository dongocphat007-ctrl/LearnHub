# Workflow EPIC-GAMI Gamification & Chứng chỉ

## Luồng chung

1. Sự kiện hoàn thành/quiz hoặc học viên mở gamification/certificate → check điều kiện và event chưa thưởng → ghi XP/badge/streak một lần, certificate chỉ khi 100% → trả UI/QR; không lộ email.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-GAMI-01 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn nhận XP và lên cấp khi học để có động lực.
- **Owner / lịch:** Giang Anh *(app `gamification` theo `DEC-008`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Cộng XP khi hoàn thành bài hoặc quiz; mỗi bài hoặc quiz chỉ cộng XP một lần; cấp độ tính theo ngưỡng XP cố định, hiển thị ở hồ sơ.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-GAMI-02 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn có huy hiệu và chuỗi ngày học (streak) kèm heatmap.
- **Owner / lịch:** Giang Anh *(app `gamification` theo `DEC-008`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Huy hiệu cấp khi đạt điều kiện và kích hoạt thông báo; streak tăng khi học trong ngày và về 0 nếu bỏ một ngày; heatmap hiện số hoạt động theo ngày.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-GAMI-03 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn xem bảng xếp hạng theo tuần để so với người khác.
- **Owner / lịch:** Giang Anh *(app `gamification` theo `DEC-008`)* / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Xếp theo XP kiếm được trong tuần; bắt đầu lại mỗi tuần; chỉ hiện tên hiển thị và ảnh đại diện, không lộ email.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-GAMI-04 — Should/P2

- **Actor/mục tiêu:** Là Học viên, tôi muốn nhận chứng chỉ PDF có mã QR khi hoàn thành khóa để chứng minh kết quả.
- **Owner / lịch:** Trang / T3 (04/01–10/01)
- **Điều kiện nghiệm thu:** Chỉ xuất khi tiến độ đạt 100%; mỗi Enrollment chỉ một chứng chỉ; QR dẫn tới trang công khai /certificates/verify/<mã>/ hiện tên, khóa học, ngày cấp; mã không tồn tại thì báo «không hợp lệ».
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-GAMI` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
