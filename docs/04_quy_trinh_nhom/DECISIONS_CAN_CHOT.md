# Quyết định nhóm cần chốt

Không để AI hoặc thành viên tự suy đoán các điểm xung đột. Nhóm trưởng ghi người quyết định, ngày, lựa chọn, lý do và REQ bị ảnh hưởng.

| ID | Mâu thuẫn/thiếu thống nhất | Ảnh hưởng | Trạng thái/đề nghị |
|---|---|---|---|
| DEC-001 | Kế hoạch tuần nói VNPay/MoMo/VietQR; SRS EPIC-PAY và REQ-PAY-02/09 nói SePay. | Provider, credentials, webhook, sandbox và demo W2–W3. | Đang chờ chốt cuối (Hiếu đã khảo sát và đề xuất SePay + VietQR + giả lập webhook `DEBUG=True` tại `docs/learnhub/architecture/payment-sandbox-research.md`). |
| DEC-002 | Lịch gốc có T1–T10; mục GitHub cũ ghi milestone Week 1–8. | Issue tracking & milestones. | **Đã chốt và cập nhật bởi DEC-006 (27/12/2026):** Giữ đúng **4 milestones (`Week 1`–`Week 4`)**, đã xóa sạch `Week 5`–`Week 10` và `Tuan_05`–`Tuan_10`. |
| DEC-003 | Tài liệu cũ ghi thư mục code LearnHub chỉ có frontend. | Cách chạy end-to-end/API/demo. | **Đã chốt (27/12/2026):** Repo đã có backend Django 6.1 + PostgreSQL 16 (`accounts`, `courses`, `orders`, `payments`, `ui`) và chạy migrate/test thành công từ Tuần 1. |
| DEC-004 | Kế hoạch ghi Gemini hoặc OpenAI; SRS không chọn provider/model. | Quota, chi phí, secrets, privacy/fallback. | Chưa chốt provider cụ thể; dùng abstraction `core/ai_service.py::ask_ai()`, key từ `.env`, có quota/cache/fallback. |
| DEC-005 | Kế hoạch ghi tổng 32 chức năng nhưng bảng truy vết ghi 33; SRS có 71 REQ (34 Must, 32 Should, 5 Could). | Scope và nghiệm thu. | **Đã áp dụng:** Dùng mã `REQ-*` trong SRS và 44 GitHub Issues làm nguồn truy vết chuẩn. |
| DEC-006 | Trễ tiến độ so với lịch 10 tuần ban đầu; cần nén toàn bộ phần còn lại xuống **3 tuần**. | Milestones GitHub, toàn bộ 44 issues, lịch bàn giao contract, đóng băng tính năng & báo cáo. | **Đã chốt (Phát — 27/12/2026):** Xem decision record chi tiết bên dưới. |
| DEC-007 | Làm rõ phạm vi tái sử dụng layout từ hệ thống Quản lý văn bản và mô hình đối tượng Học viên vs Giảng viên để các thành viên không làm lộn. | Giao diện `ui`/`templates`, model `accounts` (`Department`, `Position`, `StudentProfile`, `InstructorProfile`), hiển thị hồ sơ giảng viên/học viên ở `courses`/`learning`/`orders`. | **Đã chốt (Phát — 27/12/2026):** Xem decision record chi tiết bên dưới. |
| DEC-009 | Khóa tự đăng ký công khai (chỉ Admin cấp tài khoản, gán vai trò Học viên & thăng chức/đổi chức vụ) + gắn mác hình thức học **`Video có sẵn` (YouTube)** và **`Học trực tiếp` (Google Meet)**. | `REQ-AUTH-01/05/07`, `REQ-COURSE-02/08`, `REQ-UI-01/02`, `REQ-LEARN-02`; app `accounts`, `courses`, `ui`, `learning`. | **Đã chốt (Phát — 29/12/2026):** Xem decision record chi tiết bên dưới. |

---

## Decision Records đã chốt

```text
ID: DEC-006
Câu hỏi: Điều chỉnh tiến độ dự án từ 10 tuần ban đầu xuống còn 3 tuần còn lại sau Tuần 1 như thế nào?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 27/12/2026
Lựa chọn và lý do:
- Giữ Tuần 1 nền tảng (21/12–27/12/2026) là mốc hoàn thành đầu tiên (`Week 1`).
- Nén toàn bộ phần việc còn lại vào đúng 3 tuần:
  * Week 2 (28/12/2026–03/01/2027): Toàn bộ lõi P1 (15 issues) & bàn giao các contract nền (`role_required`, `Enrollment`, `Course`/`get_published_courses`, `ask_ai`, `order_paid`, `get_progress_percent`).
  * Week 3 (04/01–10/01/2027): Toàn bộ P1 còn lại + các tính năng nổi bật P2 (17 issues), bàn giao `refund_to_wallet` & `get_topic_mastery` chậm nhất 10/01.
  * Week 4 (11/01–17/01/2027): Hoàn thiện P2 cuối, `seed_demo` và P3 (9 issues, chỉ làm P3 sau khi P1/P2 xanh); đóng băng tính năng cuối ngày 14/01/2027; 15–17/01/2027 chỉ regression, sửa lỗi, hợp nhất báo cáo và tổng duyệt demo.
- Giữ nguyên toàn bộ 44 GitHub issues (không xóa issue), xóa sạch 6 milestones `Week 5`–`Week 10` và 6 thư mục `Tuan_05`–`Tuan_10`, phân bổ lại đủ 44 issues vào `Week 1`–`Week 4` kèm 12 phiếu nhiệm vụ từng ngày cho 4 thành viên.
Tác động tới REQ, tuần, code và demo:
- Giữ nguyên 71 mã REQ và acceptance của SRS; thực hiện nghiêm ngặt thứ tự ưu tiên P1 → P2 → P3.
- Cập nhật đồng bộ: GitHub Milestones (`Week 1`–`Week 4`), 44 GitHub Issues, `Ke_hoach_3_tuan_con_lai.md`, `TIEN_DO_DU_AN.md`, `Tuan_02`–`Tuan_04/` (12 phiếu nhiệm vụ), 12 file `EPIC-*.md`, `Ma_tran_phan_cong.md`.
- Nếu cuối Week 3 (10/01) hoặc giữa Week 4 có đầu việc P3 chưa kịp trước hạn đóng băng 14/01, ưu tiên giữ ổn định P1/P2 cho bản demo 17/01/2027.
Ngày áp dụng: 27/12/2026
```

```text
ID: DEC-009
Câu hỏi: Quy tắc cấp tài khoản học viên và phân loại nhãn hình thức học (YouTube vs Google Meet) được áp dụng như thế nào trên LearnHub?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 29/12/2026
Lựa chọn và lý do:
1. Quy tắc cấp tài khoản & thăng chức (`accounts` — điều chỉnh REQ-AUTH-01/05/07):
   - Học viên KHÔNG được tự đăng ký tài khoản ngoài trang công khai (`/accounts/register/` trả HTTP 403; Google OAuth chỉ liên kết và đăng nhập các tài khoản đã được Admin cấp sẵn, không tự tạo user mới).
   - Chỉ Quản trị viên (Admin) cấp tài khoản mới tại `/accounts/admin/users/`, gán vai trò `Học viên` (cho nhân sự ở mọi cấp bậc, ví dụ Trưởng phòng/Chuyên viên học đào tạo để nâng trình độ hoặc thăng chức) và trực tiếp điều chuyển Phòng ban / thăng chức (Chức vụ) ngay trên bảng quản trị.
2. Phân loại & gắn mác 2 hình thức học (`courses`, `ui`, `learning` — bổ sung REQ-COURSE-02/08, REQ-UI-01/02):
   - Khóa học / bài học lấy video bài giảng từ **YouTube** phải gắn mác rõ **`Video có sẵn`** (nhúng / mở video YouTube học mọi lúc).
   - Khóa học / buổi học tương tác trực tuyến phải gắn mác **`Học trực tiếp`** và học qua **Google Meet** (hiển thị lịch học; ẩn link Google Meet ở backend với người chưa đăng nhập hoặc chưa có quyền học/`Enrollment`).
Tác động tới REQ, tuần, code và demo:
- Phát (`accounts`, `core`): Đã triển khai khóa `/accounts/register/` (403), Admin cấp tài khoản & đổi vai trò/chức vụ, và cập nhật `seed_demo` có bài `[Video có sẵn]` YouTube & `[Học trực tiếp]` Google Meet.
- Nhi (`courses` — Tuần 2–4, `#27`, `#28`, `#39`): Khi mở rộng schema `courses.0003_+`, thêm lựa chọn hình thức học (`Video có sẵn` YouTube / `Học trực tiếp` Google Meet) và `LiveSession` gắn link Google Meet (ẩn link với người chưa có `Enrollment`).
- Giang Anh (`ui` — Tuần 2, `#42`): Khi nối `ui` vào `courses.Course` thật, giữ nguyên badge **`Video có sẵn`** (YouTube) / **`Học trực tiếp`** (Google Meet) và bộ lọc theo hình thức học trên `/courses/`.
Ngày áp dụng: 29/12/2026
```

```text
ID: DEC-007
Câu hỏi: Quy ước tái sử dụng layout Quản lý văn bản và phân biệt mô hình Học viên vs Giảng viên trong LearnHub như thế nào để 4 thành viên không làm lộn?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 27/12/2026
Lựa chọn và lý do:
1. Quy chuẩn Layout (từ dự án Quản lý văn bản / TLBM):
   - CHỈ kế thừa phong cách giao diện, design tokens (`src/styles/global.css`, `tailwind.config.js`), khung trang riêng (Header, Sidebar, Card, Form, Auth card, Floating AI box).
   - TUYỆT ĐỐI KHÔNG lấy bất kỳ nghiệp vụ, dữ liệu, menu hay widget nào của Quản lý văn bản (văn bản đến/đi, lịch công tác văn bản, tài liệu mật...) đưa vào LearnHub. Mỗi chức năng LearnHub xây trang riêng phục vụ đào tạo trực tuyến.
2. Phân biệt rõ 3 vai trò & mô hình đối tượng người dùng:
   - Học viên (`student`): Là NHÂN VIÊN / CÁN BỘ NỘI BỘ TRONG CÔNG TY. Gắn với `StudentProfile` gồm **Phòng ban (`Department`)**, **Chức vụ (`Position`)**, mã nhân viên/học viên (`employee_code`), lớp/nhóm học (nếu có).
   - Giảng viên (`instructor`): Là GIẢNG VIÊN THỈNH GIẢNG do công ty mời từ bên ngoài về giảng dạy (KHÔNG gắn phòng ban/chức vụ nội bộ như nhân viên công ty). Gắn với `InstructorProfile` gồm: mã giảng viên (`instructor_code`), **Bằng cấp (`degree`)**, **Trình độ / Chức danh (`qualification`)**, **Chứng chỉ chuyên môn/sư phạm (`certificates`)**, **Chuyên ngành (`specialty`)**, **Số năm kinh nghiệm (`years_of_experience`)**, **Đơn vị công tác gốc (`organization`)**, **Tiểu sử & thông tin liên hệ (`bio`, `phone`, `portfolio_url`, `avatar`)**.
   - Quản trị viên (`admin`): Quản lý tài khoản, phòng ban, chức vụ, hồ sơ giảng viên thỉnh giảng, duyệt khóa học, đối soát giao dịch và duyệt rút tiền giảng viên.
Tác động tới REQ, tuần, code và demo:
- Phát (`#2`, `#4`, Tuần 2): Xây dựng `Department`, `Position`, `StudentProfile` (nhân viên công ty) và `InstructorProfile` (giảng viên thỉnh giảng) trong `backend/accounts/`; tách form/hồ sơ hiển thị theo đúng vai trò.
- Nhi (`#27`–`#30`, `#33`, `#37`): Khi hiển thị thông tin giảng viên trên khóa học/dashboard, lấy từ `InstructorProfile` (bằng cấp, trình độ, chứng chỉ, kinh nghiệm, tiểu sử), không hiển thị nhầm phòng ban/chức vụ công ty.
- Trang (`#42`–`#45`, `#46`, `#49`, `#52`): Xây dựng trang riêng LearnHub theo design tokens & layout Quản lý văn bản (không lấy tính năng văn bản); hồ sơ học viên/chứng chỉ hiển thị đúng thông tin nhân viên công ty (phòng ban, chức vụ).
- Hiếu (`#12`–`#21`): Người mua khóa là Học viên (nhân viên công ty), người nhận thu nhập 70% (bên Nhi) là Giảng viên thỉnh giảng.
Ngày áp dụng: 27/12/2026
```

```text
ID: DEC-009
Câu hỏi: Quy tắc cấp tài khoản học viên và phân loại nhãn hình thức học (YouTube vs Google Meet) được áp dụng như thế nào trên LearnHub?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 29/12/2026
Lựa chọn và lý do:
1. Quy tắc cấp tài khoản & thăng chức (`accounts` — điều chỉnh REQ-AUTH-01/05/07):
   - Học viên KHÔNG được tự đăng ký tài khoản ngoài trang công khai (`/accounts/register/` trả HTTP 403; Google OAuth chỉ liên kết và đăng nhập các tài khoản đã được Admin cấp sẵn, không tự tạo user mới).
   - Chỉ Quản trị viên (Admin) cấp tài khoản mới tại `/accounts/admin/users/`, gán vai trò `Học viên` (cho nhân sự ở mọi cấp bậc, ví dụ Trưởng phòng/Chuyên viên học đào tạo để nâng trình độ hoặc thăng chức) và trực tiếp điều chuyển Phòng ban / thăng chức (Chức vụ) ngay trên bảng quản trị.
2. Phân loại & gắn mác 2 hình thức học (`courses`, `ui`, `learning` — bổ sung REQ-COURSE-02/08, REQ-UI-01/02):
   - Khóa học / bài học lấy video bài giảng từ **YouTube** phải gắn mác rõ **`Video có sẵn`** (nhúng / mở video YouTube học mọi lúc).
   - Khóa học / buổi học tương tác trực tuyến phải gắn mác **`Học trực tiếp`** và học qua **Google Meet** (hiển thị lịch học; ẩn link Google Meet ở backend với người chưa đăng nhập hoặc chưa có quyền học/`Enrollment`).
Tác động tới REQ, tuần, code và demo:
- Phát (`accounts`, `core`): Đã triển khai khóa `/accounts/register/` (403), Admin cấp tài khoản & đổi vai trò/chức vụ, và cập nhật `seed_demo` có bài `[Video có sẵn]` YouTube & `[Học trực tiếp]` Google Meet.
- Nhi (`courses` — Tuần 2–4, `#27`, `#28`, `#39`): Khi mở rộng schema `courses.0003_+`, thêm lựa chọn hình thức học (`Video có sẵn` YouTube / `Học trực tiếp` Google Meet) và `LiveSession` gắn link Google Meet (ẩn link với người chưa có `Enrollment`).
- Giang Anh (`ui` — Tuần 2, `#42`): Khi nối `ui` vào `courses.Course` thật, giữ nguyên badge **`Video có sẵn`** (YouTube) / **`Học trực tiếp`** (Google Meet) và bộ lọc theo hình thức học trên `/courses/`.
Ngày áp dụng: 29/12/2026
```

## Mẫu decision record

```text
ID:
Câu hỏi:
Người chốt / ngày:
Lựa chọn và lý do:
Tác động tới REQ, tuần, code và demo:
Ngày áp dụng:
```
