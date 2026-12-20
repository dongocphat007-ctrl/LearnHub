# Tuần 10 LearnHub

**Thời gian:** 22/02–28/02/2027
**Mục tiêu:** Regression, sửa lỗi, báo cáo và demo

## Demo cuối tuần

Stable release, report/slides/demo/video backup.

## Phân công tuần

- Cả nhóm: no new features, fix and regression.
- Phát: deploy/env/secrets/release.
- Nhi: demo course data.
- Hiếu: payment demo/reconciliation.
- Trang: test matrix, report/slides/demo script/video.

## REQ đến hạn hoặc đang triển khai

| REQ | EPIC | Ưu tiên | Owner | SRS | Workflow/tiêu chí |
|---|---|---|---|---|---|
| REQ-UI-03 | EPIC-UI | Must / P1 | Trang | T1–10 | Là người dùng, tôi muốn dùng được trên cả máy tính và điện thoại. Các trang chính hiển thị đúng trên tối thiểu 2 kích thước màn hình (máy tính, điện thoại), không vỡ bố cục, xử lý được trạng thái lỗi và dữ liệu rỗng. |
| REQ-UI-05 | EPIC-UI | Must / P1 | Trang | T9–10 | Là nhóm phát triển, chúng tôi cần kiểm thử toàn hệ thống và chuẩn bị báo cáo, demo. Có kịch bản test cho luồng chính; có bộ câu hỏi mẫu để test chatbot; có slide và kịch bản demo; mỗi người viết phần báo cáo module của mình. |
| REQ-OPS-03 | EPIC-OPS | Should / P2 | Phát | T9–10 | Là nhóm phát triển, chúng tôi muốn triển khai thử trước ngày bảo vệ. Bản triển khai thử chạy được các luồng chính; khóa bí mật chỉ nằm trong biến môi trường; có video demo quay sẵn làm phương án dự phòng. |

## Gate cuối tuần

- Demo được luồng nhận trong tuần; issue và PR cùng trỏ về REQ.
- Schema chỉ do owner app sửa; migration và API contract review trước tích hợp.
- Bằng chứng kiểm tra có cả luồng chính và lỗi/quyền quan trọng.
- Việc chưa xong giữ owner, ghi blocker và ngày mới; không đóng issue giả.

