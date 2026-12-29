# Nhiệm vụ Tuần 2 — Nguyễn Thị Yến Nhi

**Thời gian:** `28/12/2026 – 03/01/2027` *(Tuần 1/3 còn lại theo `DEC-006`, `DEC-008`, `DEC-009`, `DEC-010`)*  
**App phụ trách:** `courses` (gồm quiz)  
**Issues Tuần 2 (`Milestone: Week 2`):** [#27](https://github.com/dongocphat007-ctrl/LearnHub/issues/27), [#28](https://github.com/dongocphat007-ctrl/LearnHub/issues/28), [#29](https://github.com/dongocphat007-ctrl/LearnHub/issues/29), [#30](https://github.com/dongocphat007-ctrl/LearnHub/issues/30), [#33](https://github.com/dongocphat007-ctrl/LearnHub/issues/33)

## 1. Hạn bàn giao bắt buộc (Mở khóa cả nhóm)

| Hạn chót | Hạng mục bàn giao | Người nhận |
|---|---|---|
| **31/12** | Chốt schema `courses` & bàn giao hàm `courses/services.py::get_published_courses()` (trả QuerySet khóa `status=PUBLISHED` tối ưu `select_related`). | Giang Anh (`#42`), Phát (`#5`, `#12`) |
| **03/01** | Hoàn tất trọn bộ luồng Giảng viên tạo/sửa khóa → tổ chức chương/bài → gửi duyệt → Admin duyệt/từ chối → học thử bài `is_preview`. | Cả nhóm (Demo E2E Tuần 2) |

## 2. Kế hoạch chi tiết theo ngày

- **Thứ Hai 28/12 — Thứ Ba 29/12 (`#27` — `REQ-COURSE-01`, lưu ý `DEC-007` & `DEC-009`):**
  - Viết `courses/services.py` (tạo/sửa khóa học, hàm `get_published_courses()`) và views/templates quản lý khóa học cho **Giảng viên thỉnh giảng** (áp dụng `role_required("instructor", "admin")` do Phát bàn giao 29/12; dùng khung layout riêng LearnHub theo design tokens Quản lý văn bản, không lấy chức năng văn bản).
  - Hỗ trợ lựa chọn nhãn hình thức học **`Video có sẵn` (YouTube)** hoặc **`Học trực tiếp` (Google Meet)** theo `DEC-009`.
  - Khi hiển thị thông tin giảng viên trên khóa học/trang quản lý, đọc từ `InstructorProfile` của Phát (**bằng cấp, trình độ, chứng chỉ, chuyên môn, số năm kinh nghiệm, tiểu sử**), KHÔNG gán phòng ban/chức vụ nhân viên công ty cho giảng viên.
  - Bảo đảm ownership ở backend: chỉ `course.instructor == request.user` mới sửa được (người khác trả 403); trạng thái mặc định `draft`; giá `>= 0`; bắt buộc đúng 1 `Category`; chặn sửa nội dung chính khi `status == pending_review`.
  - Mở PR `feature/courses-crud` vào `develop` kèm unit tests happy path & 403.
- **Thứ Tư 30/12 — Thứ Năm 31/12 (`#28` — `REQ-COURSE-02`):**
  - Xây dựng quản lý `Section` & `Lesson` theo từng khóa của Giảng viên: thêm/sửa/xóa (có bước xác nhận trước khi xóa), sắp xếp và lưu bền vững thứ tự `order`.
  - Validate link YouTube/Google Drive/Google Meet hợp lệ hoặc tệp đúng định dạng & dung lượng cho phép; bàn giao `get_published_courses()` vào **31/12**.
  - Mở PR `feature/courses-curriculum` vào `develop`.
- **Thứ Sáu 01/01 — Thứ Bảy 02/01 (`#29` & `#30` — `REQ-COURSE-03`, `REQ-COURSE-04`):**
  - Giảng viên gửi duyệt (`draft`/`rejected` → `pending_review`): bắt buộc khóa có ít nhất **1 `Section` và 1 `Lesson`**, khóa chỉnh sửa nội dung chính trong khi chờ duyệt.
  - Màn hình Admin duyệt (`pending_review` → `published`) hoặc từ chối (`pending_review` → `rejected`, bắt buộc nhập `rejection_reason`); chặn chuyển trạng thái phi pháp; gọi `create_notification()` thông báo cho giảng viên.
  - Mở PR `feature/courses-review-workflow` vào `develop`.
- **Chủ nhật 03/01 (`#33` — `REQ-COURSE-05`):**
  - Luồng xem thử bài miễn phí: bài có `is_preview=True` thuộc khóa `published` cho phép khách/học viên chưa mua xem thử; bài `is_preview=False` hiển thị nút mua và **bị chặn 403/redirect ở backend** nếu truy cập thẳng URL khi chưa có `Enrollment`.
  - Mở PR `feature/courses-free-preview` vào `develop` kèm tests đầy đủ; hỗ trợ review chéo PR `orders`/`payments` của Phát.

## 3. Tiêu chí nghiệm thu (DoD)
- Không sửa `courses.0001_initial` hay `0002_topic_uniq_topic_course_slug`; nếu thêm trường mới tạo migration `0003_+`.
- Mọi thao tác kiểm tra quyền/ownership ở backend, pass đầy đủ unit tests trên PostgreSQL 16.
