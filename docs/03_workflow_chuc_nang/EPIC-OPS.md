# Workflow EPIC-OPS Hạ tầng, Dữ liệu mẫu & Triển khai

## Luồng chung

1. Member setup/seed/deploy → kiểm env/version/secrets → PostgreSQL 16+migrate+seed idempotent hoặc deploy → smoke-test luồng chính → log trạng thái và chỉ dẫn khôi phục.
2. Backend cưỡng chế role/ownership; frontend không thay lớp bảo mật.
3. Với thay đổi tiền, webhook hoặc event, dùng transaction/locking/idempotency theo acceptance.
4. Ghi success/error state và notification cần thiết; không nuốt lỗi hoặc trả dữ liệu user khác.

## Workflow từng REQ

### REQ-OPS-01 — Must/P1

- **Actor/mục tiêu:** Là nhóm phát triển, chúng tôi cần môi trường giống nhau trên mọi máy.
- **Owner / lịch:** Phát / T1 (đã hoàn tất)
- **Điều kiện nghiệm thu:** Repo learnhub có branch protection; docker-compose.yml chạy PostgreSQL 16; có .env.example, requirements.txt và README hướng dẫn chạy; cả nhóm chạy được migrate thành công.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-OPS-02 — Must/P1

- **Actor/mục tiêu:** Là nhóm phát triển, chúng tôi cần dữ liệu mẫu chung để kiểm thử và demo.
- **Owner / lịch:** Phát / T2–T4 (hoàn thiện trước đóng băng 14/01)
- **Điều kiện nghiệm thu:** Lệnh python manage.py seed_demo tạo người dùng ba vai trò, khóa học, đơn mẫu và một học viên có lịch sử quiz đa dạng (mạnh phần này, yếu phần kia) để Radar có hình rõ; chạy lại không tạo trùng.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

### REQ-OPS-03 — Should/P2

- **Actor/mục tiêu:** Là nhóm phát triển, chúng tôi muốn triển khai thử trước ngày bảo vệ.
- **Owner / lịch:** Phát / T4 (15/01–17/01 triển khai thử & video dự phòng)
- **Điều kiện nghiệm thu:** Bản triển khai thử chạy được các luồng chính; khóa bí mật chỉ nằm trong biến môi trường; có video demo quay sẵn làm phương án dự phòng.
- **Trình tự:** Actor bắt đầu hành động → validate tiền điều kiện/quyền → xử lý đúng rule trong tiêu chí → ghi dữ liệu/event một lần khi cần → trả kết quả hoặc nhánh lỗi phù hợp.
- **Nhánh thay thế/lỗi:** thiếu quyền, dữ liệu sai/thiếu, trạng thái không cho phép; provider/AI timeout hoặc trùng request khi liên quan. Chỉ bật nhánh nào phù hợp với REQ.

## Bàn giao

Owner và dependency theo `EPIC-OPS` được đối chiếu với `../04_quy_trinh_nhom/Ma_tran_phan_cong.md`; thay đổi contract phải có issue và reviewer trước tích hợp.
