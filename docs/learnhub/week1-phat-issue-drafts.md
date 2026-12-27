# GitHub issues — Đỗ Ngọc Phát


> **Đồng bộ lịch rút gọn (DEC-006 — 27/12/2026):** Toàn bộ 8 issues (`#2`–`#9`) đã gắn `@dongocphat007-ctrl` và phân bổ vào `Week 2` (`#2`–`#4`), `Week 3` (`#5`–`#8`), `Week 4` (`#9`).
Các issue dưới đây đã được tạo trên repository `dongocphat007-ctrl/LearnHub`:

1. [AUTH core](https://github.com/dongocphat007-ctrl/LearnHub/issues/2)
2. [Google OAuth](https://github.com/dongocphat007-ctrl/LearnHub/issues/3)
3. [Hồ sơ và quản lý người dùng](https://github.com/dongocphat007-ctrl/LearnHub/issues/4)
4. [Chatbot tư vấn khóa và đơn hàng](https://github.com/dongocphat007-ctrl/LearnHub/issues/5)
5. [Lộ trình học cá nhân hóa](https://github.com/dongocphat007-ctrl/LearnHub/issues/6)
6. [Thông báo app và email](https://github.com/dongocphat007-ctrl/LearnHub/issues/7)
7. [Gia sư AI trong bài học](https://github.com/dongocphat007-ctrl/LearnHub/issues/8)
8. [Gợi ý khóa liên quan và khóa hot](https://github.com/dongocphat007-ctrl/LearnHub/issues/9)

## 1. AUTH core: đăng ký, đăng nhập, reset và role
- **Labels:** `module:accounts`, `priority:P1`, `type:feature`
- **Milestone:** `Week 2` (28/12–03/01)
- **Workflow:** khách nhập email/mật khẩu → validate email unique và password → tạo user role staff → đăng nhập/session → phân quyền theo role admin/staff; reset link 30 phút, chỉ dùng một lần; sai login hiện lỗi chung; tài khoản inactive bị chặn.
- **Acceptance:** mapping REQ-AUTH-01–04 trong SRS.

## 2. Google OAuth
- **Labels:** `module:accounts`, `priority:P2`, `type:feature`
- **Milestone:** `Week 2` (28/12–03/01)
- **Workflow:** user bắt đầu OAuth → provider xác thực → liên kết email trùng hoặc tạo staff mặc định → chặn user inactive → chuyển về trang theo role.
- **Acceptance:** REQ-AUTH-05.

## 3. Hồ sơ và quản lý người dùng
- **Labels:** `module:accounts`, `priority:P1`, `type:feature`
- **Milestone:** `Week 2` (28/12–03/01)
- **Workflow:** user sửa họ tên/sđt/avatar, admin tìm và đổi role/lock → kiểm role/ownership → validate JPG/PNG <=2MB và cấm admin tự khóa/hạ quyền → lưu → trả kết quả.
- **Acceptance:** REQ-AUTH-06–07.

## 4. Chatbot tư vấn khóa và hỗ trợ đơn
- **Labels:** `module:chatbot`, `priority:P1`, `type:feature`
- **Milestone:** `Week 3` (04/01–10/01)
- **Workflow:** học viên gửi câu hỏi → kiểm đăng nhập/quota → nạp danh mục khóa từ DB hoặc tra đơn theo chính user → gọi `ask_ai` → lưu lịch sử/fallback → trả câu trả lời.
- **Acceptance:** REQ-AI-02–03; chatbot chỉ nêu khóa thật và không trả đơn của người khác.

## 5. Lộ trình học cá nhân hóa
- **Labels:** `module:chatbot`, `priority:P2`, `type:feature`
- **Milestone:** `Week 3` (04/01–10/01)
- **Workflow:** học viên trả lời 4–5 câu → kiểm input → AI xếp thứ tự khóa tồn tại → user xem và chọn thêm tất cả vào giỏ.
- **Acceptance:** REQ-AI-04.

## 6. Thông báo trong app và email
- **Labels:** `module:notifications`, `priority:P2`, `type:feature`
- **Milestone:** `Week 3` (04/01–10/01)
- **Workflow:** event payment/approval/comment/badge → resolve recipient → tạo notification duy nhất → email best-effort/log → user mở chuông và đánh dấu read.
- **Acceptance:** REQ-NOTI-01–02; lỗi email không rollback nghiệp vụ chính.

## 7. Gia sư AI trong bài học
- **Labels:** `module:chatbot`, `priority:P2`, `type:feature`
- **Milestone:** `Week 3` (04/01–10/01)
- **Workflow:** học viên đang xem lesson gửi câu hỏi → kiểm enrollment/lesson access/quota → prompt chỉ gồm context lesson → `ask_ai` → trả lời trong phạm vi hoặc báo ngoài phạm vi.
- **Acceptance:** REQ-AI-05.

## 8. Gợi ý khóa liên quan và khóa hot
- **Labels:** `module:chatbot`, `priority:P3`, `type:feature`
- **Milestone:** `Week 4` (11/01–17/01)
- **Workflow:** đọc danh mục/tag và enrollment của user → loại khóa đã sở hữu → gợi ý liên quan và xếp hot theo enrollment mới 30 ngày → hiển thị kết quả.
- **Acceptance:** REQ-AI-08; chỉ làm sau P1/P2.
