# Quy định cấu trúc báo cáo đồ án LearnHub

Bốn thành viên hiện hành (**Phát, Nhi, Trang, Giang Anh** theo `DEC-008` & `DEC-010`) viết phần module của mình theo cùng một cấu trúc (trong đó Phát phụ trách cả hai cụm `accounts/chatbot/notifications/core/ops` và `orders/payments`); Giang Anh chủ trì phối hợp Trang và nhóm trưởng hợp nhất. Mô tả đúng những gì đã làm, gắn nội dung với REQ và có bằng chứng. Không trình bày chức năng chưa triển khai như kết quả hoàn thành.

## Phần đầu

1. Bìa theo mẫu trường/khoa.
2. Trang thông tin đề tài, nhóm, giảng viên hướng dẫn và thời gian.
3. Lời cam đoan/lời cảm ơn nếu trường yêu cầu.
4. Tóm tắt, từ khóa, mục lục tự động.
5. Danh mục hình, bảng, viết tắt nếu có.

## Chương 1 Giới thiệu đề tài

Bối cảnh, vấn đề, mục tiêu, đối tượng, vai trò Admin/Giảng viên/Học viên, phạm vi Must/Should/Could, giới hạn, phương pháp và cấu trúc báo cáo.

## Chương 2 Cơ sở lý thuyết và công nghệ

Django, PostgreSQL 16 và các thư viện thực sự được dùng; xác thực/phân quyền, giao dịch, webhook và tích hợp AI. Ghi nguồn tham khảo; không đưa công nghệ dự kiến nhưng chưa dùng thành kết quả.

## Chương 3 Phân tích và thiết kế

SRS/use case; actor và luồng chính/ngoại lệ; ERD; kiến trúc app; luồng dữ liệu/API; quyền truy cập; xử lý lỗi, idempotency và bảo vệ dữ liệu. Có bảng truy vết `REQ → module → owner → workflow → test case`.

## Chương 4 Xây dựng hệ thống

Môi trường chạy; mỗi EPIC gồm mục tiêu, actor, workflow, model/API/UI, quyền, nhánh lỗi, ảnh kết quả và REQ được đáp ứng. Nêu rõ phần AI đề xuất và người có quyền quyết định. Hướng dẫn cài đặt dùng placeholder; không đưa secret vào báo cáo.

## Chương 5 Kiểm thử và đánh giá

Môi trường/dữ liệu; test case theo REQ (điều kiện, thao tác, expected, actual, evidence); luồng tích hợp đăng ký, tạo/duyệt khóa, order/payment/enrollment, học/quiz/progress, refund; quyền, webhook trùng, lỗi AI/provider, responsive; kết quả đạt/chưa đạt và lỗi còn lại.

## Chương 6 Kết luận và hướng phát triển

Mục tiêu đạt được, số REQ nghiệm thu, hạn chế thực tế và hướng phát triển tương lai. Phân biệt phần đã hoàn thành với phần đề xuất.

## Phần cuối

Tài liệu tham khảo theo chuẩn trường; phụ lục gồm setup, sơ đồ/API/test case cần thiết. Loại bỏ token, email cá nhân và dữ liệu giao dịch thật khỏi ảnh/log.

## Quy tắc trình bày

- Mẫu trường về lề, font, cỡ chữ, bìa và đánh số trang là chuẩn; nếu chưa có, nhóm trưởng chốt một template trước khi viết.
- Dùng Heading styles cho mục lục tự động; hình/bảng có số, caption và được dẫn trong nội dung.
- Mỗi kết luận kỹ thuật cần bằng chứng (test, ảnh, log đã làm sạch, PR/commit).
- Tên thuật ngữ/module thống nhất với SRS; giải thích lần đầu xuất hiện.
- Mỗi thành viên viết mục tiêu → workflow → thiết kế → triển khai → test → giới hạn cho module mình.
- T9 nộp nội dung module và test evidence; T10 hợp nhất, rà trích dẫn, sửa lỗi và tập demo.
- Số trang cuối cùng theo yêu cầu trường; không tự kéo dài nội dung để đạt số trang.

## Mẫu phần module cá nhân

```text
Tên thành viên / module / REQ
1. Mục tiêu và phạm vi
2. Actor, quyền và điều kiện trước
3. Workflow (luồng chính và nhánh lỗi)
4. Thiết kế dữ liệu, API và UI
5. Triển khai, quyết định kỹ thuật
6. Kiểm thử: case, expected, actual, evidence
7. Kết quả, giới hạn, phần chưa xong
8. PR/commit liên quan
```
