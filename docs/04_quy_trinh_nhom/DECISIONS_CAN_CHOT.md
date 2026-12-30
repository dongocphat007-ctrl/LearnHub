# Quyết định nhóm cần chốt

Không để AI hoặc thành viên tự suy đoán các điểm xung đột. Nhóm trưởng ghi người quyết định, ngày, lựa chọn, lý do và REQ bị ảnh hưởng.

| ID | Mâu thuẫn/thiếu thống nhất | Ảnh hưởng | Trạng thái/đề nghị |
|---|---|---|---|
| DEC-001 | Kế hoạch tuần cũ nói VNPay/MoMo/VietQR; SRS EPIC-PAY và REQ-PAY-02/09 nói SePay. | Provider, credentials, webhook, sandbox và demo W2–W4. | **Đã chốt (Phát — 29/12/2026):** Dùng **SePay + VietQR + giả lập webhook `DEBUG=True`** theo khảo sát `docs/learnhub/architecture/payment-sandbox-research.md`. |
| DEC-002 | Lịch gốc có T1–T10; mục GitHub cũ ghi milestone Week 1–8. | Issue tracking & milestones. | **Đã chốt và cập nhật bởi DEC-006 (27/12/2026):** Giữ đúng **4 milestones (`Week 1`–`Week 4`)**, đã xóa sạch `Week 5`–`Week 10` và `Tuan_05`–`Tuan_10`. |
| DEC-003 | Tài liệu cũ ghi thư mục code LearnHub chỉ có frontend. | Cách chạy end-to-end/API/demo. | **Đã chốt (27/12/2026):** Repo đã có backend Django 6.1 + PostgreSQL 16 và chạy migrate/test thành công từ Tuần 1. |
| DEC-004 | Kế hoạch ghi Gemini hoặc OpenAI; SRS không chọn provider/model. | Quota, chi phí, secrets, privacy/fallback. | **Đã áp dụng abstraction (`core/ai_service.py::ask_ai()`):** Hỗ trợ cấu hình `AI_PROVIDER` (`gemini` / `openai` / `fallback`) qua `.env`, có quota/ngày, cache và fallback an toàn. |
| DEC-005 | Kế hoạch ghi tổng 32 chức năng nhưng bảng truy vết ghi 33; SRS có 71 REQ (34 Must, 32 Should, 5 Could). | Scope và nghiệm thu. | **Đã áp dụng:** Dùng mã `REQ-*` trong SRS và 44 GitHub Issues làm nguồn truy vết chuẩn. |
| DEC-006 | Trễ tiến độ so với lịch 10 tuần ban đầu; cần nén toàn bộ phần còn lại xuống **3 tuần**. | Milestones GitHub, toàn bộ 44 issues, lịch bàn giao contract, đóng băng tính năng & báo cáo. | **Đã chốt (Phát — 27/12/2026):** Xem decision record chi tiết bên dưới. |
| DEC-007 | Làm rõ phạm vi tái sử dụng layout từ hệ thống Quản lý văn bản và mô hình đối tượng Học viên vs Giảng viên để các thành viên không làm lộn. | Giao diện `ui`/`templates`, model `accounts` (`Department`, `Position`, `StudentProfile`, `InstructorProfile`), hiển thị hồ sơ giảng viên/học viên ở `courses`/`learning`/`orders`. | **Đã chốt (Phát — 27/12/2026):** Xem decision record chi tiết bên dưới. |
| DEC-008 | Bổ sung thành viên **Giang Anh** từ đầu Tuần 2 (`28/12/2026`) và tách miền app để cân tải cho Nhi & Trang mà không xung đột migration. | Phân công thành viên, `Ma_tran_phan_cong.md`, `AGENTS.md`, `Ke_hoach_3_tuan_con_lai.md`, các phiếu nhiệm vụ `Tuan_02`–`Tuan_04`, `EPIC-*.md` và 7 issues (`#42`, `#45`, `#46`, `#35`, `#48`, `#37`, `#52`). | **Đã chốt (Phát — 28/12/2026):** Xem decision record chi tiết bên dưới. |
| DEC-009 | Khóa tự đăng ký công khai (chỉ Admin cấp tài khoản, gán vai trò Học viên & thăng chức/đổi chức vụ) + gắn mác hình thức học **`Video có sẵn` (YouTube)** và **`Học trực tiếp` (Google Meet)**. | `REQ-AUTH-01/05/07`, `REQ-COURSE-02/08`, `REQ-UI-01/02`, `REQ-LEARN-02`; app `accounts`, `courses`, `ui`, `learning`. | **Đã chốt (Phát — 29/12/2026):** Xem decision record chi tiết bên dưới. |
| DEC-010 | **Nguyễn Phan Minh Hiếu (`@sidehieu03-collab`) rút khỏi nhóm ngày `29/12/2026`**; nhóm trưởng **Đỗ Ngọc Phát** tiếp quản toàn bộ `orders` & `payments` (`#12`–`#21`), chốt đội hình **4 thành viên (Phát, Nhi, Trang, Giang Anh)**. | `AGENTS.md`, `CODEOWNERS`, `Ma_tran_phan_cong.md`, toàn bộ kế hoạch `Tuan_02`–`Tuan_04`, `EPIC-ORDER`, `EPIC-PAY`, PR `#62`–`#64` và Issues `#12`–`#21`. | **Đã chốt (Phát — 29/12/2026):** Xem decision record chi tiết bên dưới. |

---

## Decision Records đã chốt

```text
ID: DEC-001
Câu hỏi: Thống nhất cổng thanh toán cho LearnHub giữa đề xuất VNPay/MoMo/VietQR trong kế hoạch cũ và SePay trong SRS EPIC-PAY như thế nào?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 29/12/2026
Lựa chọn và lý do:
- Chọn SePay + VietQR làm cổng thanh toán chính, kết hợp chế độ giả lập webhook (`REQ-PAY-04`, chỉ bật khi `DEBUG=True`, gọi cùng hàm xử lý với webhook thật) để khớp 100% tiêu chí nghiệm thu của SRS (`REQ-PAY-01`..`05`, `09`) và demo ổn định không phụ thuộc mạng/ngân hàng.
- Khai báo tập trung biến cấu hình `SEPAY_BANK_NAME`, `SEPAY_ACCOUNT_NUMBER`, `SEPAY_ACCOUNT_NAME`, `SEPAY_WEBHOOK_API_KEY`, `EDU_SCHOLARSHIP_DISCOUNT_PERCENT`, `EDU_SCHOLARSHIP_MAX_DISCOUNT` trong `backend/config/settings.py` và `.env.example` (không commit secret thật).
Tác động tới REQ, tuần, code và demo:
- Mở khóa chính thức cho Issue `#14` (`REQ-PAY-01`, `REQ-PAY-02`) và toàn bộ luồng Ví/Đối soát (`#16`, `#18`, `#20`).
Ngày áp dụng: 29/12/2026
```

```text
ID: DEC-006
Câu hỏi: Điều chỉnh tiến độ dự án từ 10 tuần ban đầu xuống còn 3 tuần còn lại sau Tuần 1 như thế nào?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 27/12/2026
Lựa chọn và lý do:
- Giữ Tuần 1 nền tảng (21/12–27/12/2026) là mốc hoàn thành đầu tiên (`Week 1`).
- Nén toàn bộ phần việc còn lại vào đúng 3 tuần:
  * Week 2 (28/12/2026–03/01/2027): Toàn bộ lõi P1 (15 issues) & bàn giao các contract nền (`role_required`, `Enrollment`, `Course`/`get_published_courses`, `ask_ai`, `order_paid`, `get_progress_percent`).
  * Week 3 (04/01–10/01/2027): Toàn bộ P1 còn lại + các tính năng nổi bật P2, bàn giao `get_effective_price`, `refund_to_wallet` & `get_topic_mastery` chậm nhất 10/01.
  * Week 4 (11/01–17/01/2027): Hoàn thiện P2 cuối, `seed_demo` và P3 (chỉ làm P3 sau khi P1/P2 xanh); đóng băng tính năng cuối ngày 14/01/2027; 15–17/01/2027 chỉ regression, sửa lỗi, hợp nhất báo cáo và tổng duyệt demo `v1.0`.
- Giữ nguyên toàn bộ 44 GitHub issues và 71 mã REQ, xóa sạch 6 milestones `Week 5`–`Week 10` và 6 thư mục `Tuan_05`–`Tuan_10`.
Tác động tới REQ, tuần, code và demo:
- Giữ nguyên 71 mã REQ và acceptance của SRS; thực hiện nghiêm ngặt thứ tự ưu tiên P1 → P2 → P3.
Ngày áp dụng: 27/12/2026
```

```text
ID: DEC-007
Câu hỏi: Quy ước tái sử dụng layout Quản lý văn bản và phân biệt mô hình Học viên vs Giảng viên trong LearnHub như thế nào để các thành viên không làm lộn?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 27/12/2026
Lựa chọn và lý do:
1. Quy chuẩn Layout (từ dự án Quản lý văn bản / TLBM):
   - CHỈ kế thừa phong cách giao diện, design tokens (`src/styles/global.css`, `tailwind.config.js`), khung trang riêng (Header, Sidebar, Card, Form, Auth card, Floating AI box).
   - TUYỆT ĐỐI KHÔNG lấy bất kỳ nghiệp vụ, dữ liệu, menu hay widget nào của Quản lý văn bản đưa vào LearnHub. Mỗi chức năng LearnHub xây trang riêng phục vụ đào tạo trực tuyến, hỗ trợ đầy đủ Light/Dark mode và responsive.
2. Phân biệt rõ 3 vai trò & mô hình đối tượng người dùng:
   - Học viên (`student`): Là NHÂN VIÊN / CÁN BỘ NỘI BỘ TRONG CÔNG TY. Gắn với `StudentProfile` gồm **Phòng ban (`Department`)**, **Chức vụ (`Position`)**, mã nhân viên (`employee_code`), đơn vị/lớp (`work_unit`).
   - Giảng viên (`instructor`): Là GIẢNG VIÊN THỈNH GIẢNG do công ty mời từ bên ngoài về giảng dạy. Gắn với `InstructorProfile` gồm: mã giảng viên (`instructor_code`), **Bằng cấp (`degree`)**, **Trình độ / Chức danh (`qualification`)**, **Chứng chỉ (`certificates`)**, **Chuyên ngành (`specialty`)**, **Số năm kinh nghiệm (`years_of_experience`)**, **Đơn vị công tác gốc (`organization`)**, **Tiểu sử & liên hệ (`bio`, `phone`, `portfolio_url`, `avatar`)**.
   - Quản trị viên (`admin`): Quản lý tài khoản, phòng ban, chức vụ, hồ sơ giảng viên thỉnh giảng, duyệt khóa học, đối soát giao dịch và duyệt rút tiền giảng viên.
Tác động tới REQ, tuần, code và demo:
- Phát (`accounts`, `orders`, `payments`): Đã xây `Department`, `Position`, `StudentProfile`, `InstructorProfile`; người mua khóa là Học viên (nhân viên công ty).
- Nhi (`courses`): Hiển thị giảng viên từ `InstructorProfile` (bằng cấp, trình độ, chứng chỉ, kinh nghiệm, tiểu sử).
- Trang (`learning`): Chứng chỉ PDF & hồ sơ học tập hiển thị đúng thông tin nhân viên công ty (phòng ban, chức vụ).
- Giang Anh (`ui`, `community`, `gamification`, `lecturer`): Dùng đúng design tokens LearnHub, Dashboard giảng viên thỉnh giảng (`#37`) đọc `InstructorProfile`.
Ngày áp dụng: 27/12/2026
```

```text
ID: DEC-008
Câu hỏi: Khi bổ sung thành viên Giang Anh từ đầu Tuần 2 (28/12/2026), phân bổ lại các issues trong 3 tuần (Week 2–Week 4) như thế nào để cân tải cho Nhi & Trang, giữ nguyên 71 REQ/44 issues và tuyệt đối không xung đột migration?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 28/12/2026
Lựa chọn và lý do:
- Tách rạch ròi miền app độc lập — mỗi app chỉ có đúng 1 owner tạo migration:
  * Nhi (`courses`, 10 issues): `#27`–`#30`, `#33`, `#34`, `#36`, `#38`, `#39`, `#40` (tập trung trọn vẹn lõi khóa học, AI Quiz/Topic, Flashcard AI, Review Quiz, Bài tập, Live).
  * Trang (`learning`, 6 issues lõi sâu): `#43`, `#44`, `#47`, `#49`, `#50`, `#51` (Enrollment, Player, QuizAttempt, VideoNote, Chứng chỉ QR, Skill Radar & Hoàn tiền thông minh) + phối hợp QA/báo cáo.
  * Giang Anh (7 issues — 0 xung đột migration): tiếp nhận `ui` (không có migration: `#42`, `#46`), lập 3 app độc lập `community` (`#45` Review/Wishlist, `#35` Q&A bài học), `gamification` (`#48` XP/Level/Huy hiệu/Streak/Leaderboard), `lecturer` (`#37` Dashboard giảng viên thỉnh giảng, 70% thu nhập `order_paid` & PayoutRequest ở đầu Tuần 4), và chủ trì `#52` QA/hợp nhất báo cáo cùng Trang.
  * Dời `#19` (Referral) và `#37` (Dashboard GV/Payout) sang đầu Tuần 4 (`11–13/01`) để cân tải giữa Week 3 (15 issues) và Week 4 (11 issues).
Tác động tới REQ, tuần, code và demo:
- Giữ nguyên 71 REQ, 44 GitHub issues, hạn đóng băng tính năng 14/01/2027 và lịch demo 17/01/2027.
Ngày áp dụng: 28/12/2026
```

```text
ID: DEC-009
Câu hỏi: Quy tắc cấp tài khoản học viên và phân loại nhãn hình thức học (YouTube vs Google Meet) được áp dụng như thế nào trên LearnHub?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 29/12/2026
Lựa chọn và lý do:
1. Quy tắc cấp tài khoản & thăng chức (`accounts` — điều chỉnh REQ-AUTH-01/05/07):
   - Học viên KHÔNG được tự đăng ký tài khoản ngoài trang công khai (`/accounts/register/` trả HTTP 403; Google OAuth chỉ liên kết và đăng nhập các tài khoản đã được Admin cấp sẵn, không tự tạo user mới).
   - Chỉ Quản trị viên (Admin) cấp tài khoản mới tại `/accounts/admin/users/`, gán vai trò `Học viên` và trực tiếp điều chuyển Phòng ban / thăng chức (Chức vụ) ngay trên bảng quản trị.
2. Phân loại & gắn mác 2 hình thức học (`courses`, `ui`, `learning` — bổ sung REQ-COURSE-02/08, REQ-UI-01/02):
   - Khóa học / bài học lấy video bài giảng từ **YouTube** gắn mác rõ **`Video có sẵn`**.
   - Khóa học / buổi học tương tác trực tuyến gắn mác **`Học trực tiếp`** qua **Google Meet** (ẩn link Google Meet ở backend với người chưa đăng nhập hoặc chưa có `Enrollment`).
Tác động tới REQ, tuần, code và demo:
- Phát (`accounts`, `core`, `orders`): Đã triển khai khóa `/accounts/register/` (403), Admin cấp tài khoản & đổi vai trò/chức vụ; mọi nút yêu cầu đăng nhập ở `orders`/`payments` phải trỏ về `/accounts/login/` (không trỏ `/accounts/register/`).
- Nhi (`courses` — `#27`, `#28`, `#39`) & Giang Anh (`ui` — `#42`): Giữ và đồng bộ badge **`Video có sẵn`** (YouTube) / **`Học trực tiếp`** (Google Meet).
Ngày áp dụng: 29/12/2026
```

```text
ID: DEC-010
Câu hỏi: Sau khi Nguyễn Phan Minh Hiếu rút khỏi nhóm vào ngày 29/12/2026, ai tiếp quản phân hệ `orders` & `payments` và xử lý 3 PR đang mở (#62, #63, #64) như thế nào?
Người chốt / ngày: Đỗ Ngọc Phát (nhóm trưởng) / 29/12/2026
Lựa chọn và lý do:
- Ghi nhận Nguyễn Phan Minh Hiếu (`@sidehieu03-collab`) rút khỏi nhóm từ ngày `29/12/2026` (sau khi hoàn thành phần nền tảng Tuần 1 ở PR `#22` và để lại 3 PR xếp chồng `#62`, `#63`, `#64`).
- Đội hình chính thức của LearnHub chốt lại đúng **4 thành viên**: **Đỗ Ngọc Phát** (Nhóm trưởng), **Nguyễn Thị Yến Nhi**, **Huỳnh Thị Kim Trang**, **Giang Anh** (bổ sung từ `DEC-008`).
- Nhóm trưởng **Đỗ Ngọc Phát** trực tiếp tiếp quản toàn bộ quyền sở hữu `backend/orders/` và `backend/payments/` (`EPIC-ORDER`: `REQ-ORDER-01`–`07`; `EPIC-PAY`: `REQ-PAY-01`–`06`, `08`–`10`; 3 contract `order_paid`, `get_effective_price`, `refund_to_wallet`; toàn bộ 10 GitHub Issues `#12`–`#21`). Lý do khả thi về tải: Phát đã hoàn thành sớm toàn bộ khối code Tuần 2 của `accounts`/`core`/`notifications` trên nhánh local ngay ngày `29/12`, và các nhánh `orders`/`payments` đã có sẵn ~85% khung code từ PR `#62`–`#64`.
- Quy trình kỹ thuật tiếp quản PR `#62`, `#63`, `#64`:
  1. Không merge trực tiếp PR `#62`–`#64` khi còn lỗi bảo mật/logic tiền/UI và người tạo đã rời nhóm.
  2. Sau khi Phát merge nhánh Tuần 2 (`accounts` + `base.html` mới + `core` + `notifications`) vào `develop`, Phát checkout/cherry-pick từng tầng (`week2` → `week3` → `week4`) sang nhánh do Phát đứng tên, sửa triệt để các lỗi đã audit (Open Redirect, race condition, regex SePay, đối soát `WalletTopUp`, hoàn lượt `Voucher`, hủy `GiftCode` khi refund, link `accounts:login` theo `DEC-009`, và UI design tokens Dark Mode/responsive theo `DEC-007`).
  3. Đóng PR `#62`–`#64` cũ kèm ghi chú chuyển giao `DEC-010`, gán lại Issues `#12`–`#21` cho `@dongocphat007-ctrl`, và mời **Trang** / **Nhi** / **Giang Anh** làm Reviewer độc lập cho các PR mới của Phát (tuân thủ nguyên tắc reviewer khác tác giả).
Tác động tới REQ, tuần, code và demo:
- Giữ nguyên 100% phạm vi 71 REQ, 44 GitHub issues và tất cả mốc bàn giao contract (`order_paid` **03/01**, `get_effective_price` **07/01**, `refund_to_wallet` **10/01**, Hóa đơn/Excel/Doanh thu & Referral **12–13/01**).
- Cập nhật đồng bộ `AGENTS.md`, `CODEOWNERS`, `Ma_tran_phan_cong.md`, `Ke_hoach_3_tuan_con_lai.md`, `TIEN_DO_DU_AN.md`, `Tuan_02`–`Tuan_04/` (gộp phiếu của Hiếu vào phiếu của Phát, giữ đủ **12 phiếu cho 4 thành viên × 3 tuần**), `EPIC-ORDER.md`, `EPIC-PAY.md`, quy định báo cáo và tài liệu phân công nhóm.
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
