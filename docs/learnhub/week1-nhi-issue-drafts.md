# Draft GitHub Issues — Nguyễn Thị Yến Nhi (`courses`, `quiz`, `lecturer`)


> **Đồng bộ lịch rút gọn (DEC-006 — 27/12/2026):** Toàn bộ 13 issues (`#26`–`#30`, `#33`–`#40`) đã cập nhật Milestone trên GitHub: `Week 1` (`#26`), `Week 2` (`#27`–`#30`, `#33`), `Week 3` (`#34`–`#37`), `Week 4` (`#38`–`#40`).
Các issue dưới đây bao phủ toàn bộ phạm vi phụ trách của **Nguyễn Thị Yến Nhi** (`EPIC-COURSE`: `REQ-COURSE-01`–`08`; `EPIC-INSTR`: `REQ-INSTR-01`–`03`; `EPIC-AI`: `REQ-AI-06`–`07`; `EPIC-RADAR`: `REQ-RADAR-01`, `REQ-RADAR-06` cùng đầu mối contract `get_published_courses()`), tuân thủ mẫu bắt buộc trong `AGENTS.md`.

> **Trạng thái đăng GitHub:** Đã tạo đầy đủ **13 issues (`#26`–`#30`, `#33`–`#40`)** trên `dongocphat007-ctrl/LearnHub`, gắn nhãn `module:courses` và gán cho `@nhi150807-blip`.

## Bảng tổng hợp

| # | GitHub Issue | Tiêu đề | REQ | Ưu tiên | Milestone |
|---|---|---|---|---|---|
| 1 | [#26](https://github.com/dongocphat007-ctrl/LearnHub/issues/26) | `[T1][Foundation] Milestones/Labels, ERD Course/Lesson/Quiz, model nền & Django Admin` | Foundation T1 | P1 | `Week 1` |
| 2 | [#27](https://github.com/dongocphat007-ctrl/LearnHub/issues/27) | `[COURSE-01] Tạo và sửa khóa học` | `REQ-COURSE-01` | P1 | `Week 2` |
| 3 | [#28](https://github.com/dongocphat007-ctrl/LearnHub/issues/28) | `[COURSE-02] Tổ chức chương, bài học, thứ tự & tài liệu/link` | `REQ-COURSE-02` | P1 | `Week 2` |
| 4 | [#29](https://github.com/dongocphat007-ctrl/LearnHub/issues/29) | `[COURSE-03] Giảng viên gửi khóa học đi duyệt` | `REQ-COURSE-03` | P1 | `Week 2` |
| 5 | [#30](https://github.com/dongocphat007-ctrl/LearnHub/issues/30) | `[COURSE-04] Admin duyệt hoặc từ chối khóa học` | `REQ-COURSE-04` | P1 | `Week 2` |
| 6 | [#33](https://github.com/dongocphat007-ctrl/LearnHub/issues/33) | `[COURSE-05] Học thử bài miễn phí (is_preview) & hàm get_published_courses()` | `REQ-COURSE-05` | P1 | `Week 2` |
| 7 | [#34](https://github.com/dongocphat007-ctrl/LearnHub/issues/34) | `[AI-06][RADAR-01] AI sinh quiz, tóm tắt bài học & gắn chủ đề (Topic) cho câu hỏi` | `REQ-AI-06`, `REQ-RADAR-01` | P1 | `Week 3` |
| 8 | [#35](https://github.com/dongocphat007-ctrl/LearnHub/issues/35) | `[COURSE-06] Hỏi đáp (Q&A) dưới mỗi bài học và đánh dấu đã giải quyết` | `REQ-COURSE-06` | P2 | `Week 3` |
| 9 | [#36](https://github.com/dongocphat007-ctrl/LearnHub/issues/36) | `[AI-07] Flashcard AI từ bài học và ôn tập lặp lại ngắt quãng` | `REQ-AI-07` | P2 | `Week 3` |
| 10 | [#37](https://github.com/dongocphat007-ctrl/LearnHub/issues/37) | `[INSTR-01][INSTR-02][INSTR-03] Dashboard giảng viên, thu nhập 70% & yêu cầu rút tiền` | `REQ-INSTR-01`–`03` | P2 | `Week 3` |
| 11 | [#38](https://github.com/dongocphat007-ctrl/LearnHub/issues/38) | `[RADAR-06] Sinh quiz ôn tập đúng chủ đề yếu (generate_review_quiz)` | `REQ-RADAR-06` | P2 | `Week 4` |
| 12 | [#40](https://github.com/dongocphat007-ctrl/LearnHub/issues/40) | `[COURSE-07] Bài tập theo chương, giảng viên chấm điểm & AI nhận xét sơ bộ` | `REQ-COURSE-07` | P3 | `Week 4` |
| 13 | [#39](https://github.com/dongocphat007-ctrl/LearnHub/issues/39) | `[COURSE-08] Lớp học live & lệnh nhắc lịch qua email (send_live_reminders)` | `REQ-COURSE-08` | P3 | `Week 4` |

---

## Issue 1 (`#26`) — `[T1][Foundation] Milestones/Labels, ERD Course/Lesson/Quiz, model nền & Django Admin`

- **Labels:** `module:courses`, `priority:P1`, `type:docs`, `type:feature`
- **Milestone:** `Week 1`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: Tuần 1 — Phân công Nhi (Foundation cho EPIC-COURSE, EPIC-INSTR, REQ-AI-06/07, REQ-RADAR-01/06)
Actor và mục tiêu: Nhóm phát triển cần Milestones/Labels chuẩn, ERD cho Course/Lesson/Quiz/Topic, khung model Django và Django Admin để quản lý dữ liệu khóa học trước khi code nghiệp vụ T2–T4.
Điều kiện trước / quyền: Repo đã có `accounts.User` (Phát T1, đăng nhập bằng `email`) và PostgreSQL 16 trên port 55432. Chỉ Nhi tạo migration cho app `courses`.
Luồng chính (đánh số bước):
1. Thiết lập 10 Milestones (`Week 1`–`Week 10`) và bổ sung bộ Labels chuẩn theo `docs/learnhub/github-project-setup.md`.
2. Tạo danh sách issues cho phạm vi Nhi phụ trách (`EPIC-COURSE`, `EPIC-INSTR`, `AI-06/07`, `RADAR-01/06`).
3. Dựng ERD Mermaid tại `docs/learnhub/architecture/erd-course-lesson-quiz.md` (khớp đầu nối `orders` của Hiếu và `learning`/`QuizAttempt` của Trang).
4. Tạo app Django `backend/courses/` với model nền, constraints Django 6.1, chống trùng slug, migrations và đăng ký Django Admin.
Nhánh lỗi / ngoại lệ / timeout:
- Không tạo `QuizAttempt`/`AttemptAnswer` (thuộc ownership Trang — `REQ-RADAR-02`).
- Chưa xử lý upload video/file thật ở T1 (dùng URL/metadata trước).
Dữ liệu đọc/ghi, API/event và ownership:
- Sở hữu Nhi: `backend/courses/`, `docs/learnhub/architecture/erd-course-lesson-quiz.md`, `docs/learnhub/week1-nhi-issue-drafts.md`, `docs/learnhub/week1-nhi-completion.md`.
- Tham chiếu: `accounts.User` (Phát).
- Đầu nối cung cấp: `courses.Course`, `courses.Lesson`, `courses.Topic` + `courses.Question`.
Acceptance:
- Có đủ Milestones, Labels và issues của Nhi trên GitHub.
- Có ERD Mermaid rõ ràng, không đụng ownership.
- `manage.py check`, `makemigrations courses`, `migrate` và `test courses` pass.
- Django Admin quản lý/nhập được Category, Course, Section, Lesson, Topic, Quiz, Question, Choice.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `accounts.User` (Phát T1).
Bằng chứng kiểm tra: Output `check`/`migrate`/`test` (10/10 unit tests) và ảnh chụp Django Admin.
```

---

## Issue 2 (`#27`) — `[COURSE-01] Tạo và sửa khóa học`

- **Labels:** `module:courses`, `priority:P1`, `type:feature`
- **Milestone:** `Week 2`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-01 (EPIC-COURSE)
Actor và mục tiêu: Là Giảng viên, tôi muốn tạo và sửa khóa học (tên, mô tả, ảnh bìa, giá, danh mục) để mở bán.
Điều kiện trước / quyền: User đã đăng nhập có quyền giảng viên; chỉ chủ khóa (`course.instructor == request.user`) mới được sửa.
Luồng chính (đánh số bước):
1. Giảng viên mở form tạo/sửa khóa học và nhập tên, mô tả, ảnh bìa, giá (VND), chọn đúng 1 danh mục.
2. Backend kiểm tra quyền và ownership (nếu sửa).
3. Validate dữ liệu: giá không âm (`>= 0`), danh mục bắt buộc và tồn tại, slug tự chống trùng.
4. Lưu khóa học qua service layer với trạng thái mặc định `draft` khi tạo mới.
5. Trả về trang chi tiết quản lý khóa học kèm thông báo thành công.
Nhánh lỗi / ngoại lệ / timeout:
- Không phải chủ khóa → 403 Forbidden.
- Giá âm hoặc thiếu danh mục → trả lỗi validation tiếng Việt.
- Trạng thái không cho phép sửa trực tiếp (vd đang chờ duyệt) → chặn sửa nội dung chính.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `courses.Course`.
- Đọc: `courses.Category`, `accounts.User` (Phát).
Acceptance:
- Chỉ chủ khóa mới sửa được.
- Trạng thái mặc định là nháp (`draft`).
- Giá không âm.
- Mỗi khóa thuộc đúng một danh mục.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `accounts.User` (Phát T1), `courses` models T1.
Bằng chứng kiểm tra: Test happy path tạo/sửa, test user khác bị 403, test giá âm và thiếu danh mục.
```

---

## Issue 3 (`#28`) — `[COURSE-02] Tổ chức chương, bài học, thứ tự & tài liệu/link`

- **Labels:** `module:courses`, `priority:P1`, `type:feature`
- **Milestone:** `Week 2`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-02 (EPIC-COURSE)
Actor và mục tiêu: Là Giảng viên, tôi muốn tổ chức chương và bài học, tải video, tài liệu hoặc gắn link YouTube, Drive.
Điều kiện trước / quyền: Chỉ chủ khóa học (`course.instructor == request.user`) và khóa đang ở trạng thái cho phép chỉnh sửa mới được thêm/sửa/xóa/sắp xếp chương và bài học.
Luồng chính (đánh số bước):
1. Giảng viên tạo/sửa chương (`Section`) và bài học (`Lesson`) trong khóa học của mình.
2. Backend kiểm tra ownership khóa học, định dạng/dung lượng tệp tải lên hoặc tính hợp lệ của URL YouTube/Google Drive.
3. Sắp xếp lại thứ tự `order` của chương và bài học và lưu bền vững vào CSDL.
4. Khi xóa chương hoặc bài học, yêu cầu xác nhận trước khi thực hiện xóa.
Nhánh lỗi / ngoại lệ / timeout:
- Không phải chủ khóa → 403 Forbidden.
- Link sai định dạng hoặc tệp vượt dung lượng/sai đuôi cho phép → từ chối kèm thông báo lỗi tiếng Việt.
- Khóa học đang `pending_review` → chặn chỉnh sửa cấu trúc nội dung chính.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `courses.Section`, `courses.Lesson`.
- Đọc: `courses.Course`.
Acceptance:
- Sắp xếp được thứ tự chương và bài và lưu đúng thứ tự.
- Chỉ nhận link hợp lệ hoặc tệp đúng định dạng và dung lượng cho phép.
- Xóa chương hoặc bài có bước xác nhận.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `REQ-COURSE-01`.
Bằng chứng kiểm tra: Test lưu thứ tự chương/bài, test từ chối tệp/link không hợp lệ, test chặn giảng viên khác sửa/xóa.
```

---

## Issue 4 (`#29`) — `[COURSE-03] Giảng viên gửi khóa học đi duyệt`

- **Labels:** `module:courses`, `priority:P1`, `type:feature`
- **Milestone:** `Week 4`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-03 (EPIC-COURSE)
Actor và mục tiêu: Là Giảng viên, tôi muốn gửi khóa học đi duyệt khi đã hoàn thiện nội dung.
Điều kiện trước / quyền: User là chủ khóa học (`course.instructor == request.user`); khóa học đang ở trạng thái `draft` (hoặc `rejected` gửi duyệt lại).
Luồng chính (đánh số bước):
1. Giảng viên bấm «Gửi duyệt» trên trang quản lý khóa học.
2. Service kiểm tra ownership, trạng thái hiện tại và điều kiện khóa học có ít nhất 1 `Section` và ít nhất 1 `Lesson`.
3. Chuyển trạng thái sang `pending_review` và khóa quyền sửa nội dung chính trong thời gian chờ duyệt.
Nhánh lỗi / ngoại lệ / timeout:
- Khóa học chưa có đủ tối thiểu 1 chương và 1 bài → từ chối chuyển trạng thái, báo rõ điều kiện còn thiếu.
- Khóa đang `pending_review` mà giảng viên cố sửa nội dung chính → backend chặn 400/403.
- Không phải chủ khóa → 403 Forbidden.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `courses.Course.status`.
- Đọc: `courses.Section`, `courses.Lesson`.
Acceptance:
- Chỉ gửi được khi khóa có ít nhất 1 chương và 1 bài.
- Trạng thái chuyển từ nháp sang chờ duyệt (`pending_review`).
- Trong lúc chờ duyệt không sửa được nội dung chính.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `REQ-COURSE-01`, `REQ-COURSE-02`.
Bằng chứng kiểm tra: Test gửi duyệt thành công khi đủ chương/bài, test chặn khóa rỗng, test khóa chỉnh sửa khi đang `pending_review`.
```

---

## Issue 5 (`#30`) — `[COURSE-04] Admin duyệt hoặc từ chối khóa học`

- **Labels:** `module:courses`, `priority:P1`, `type:feature`
- **Milestone:** `Week 4`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-04 (EPIC-COURSE)
Actor và mục tiêu: Là Admin, tôi muốn duyệt hoặc từ chối khóa học để bảo đảm chất lượng trước khi xuất bản.
Điều kiện trước / quyền: Chỉ user có vai trò `admin` mới được thực hiện; khóa học phải đang ở trạng thái `pending_review`.
Luồng chính (đánh số bước):
1. Admin xem danh sách khóa học `pending_review` và nội dung chi tiết.
2. Nếu duyệt: chuyển `status = published`, xóa `rejection_reason` cũ (nếu có), hiển thị công khai trên danh sách/trang chủ.
3. Nếu từ chối: bắt buộc nhập `rejection_reason` không rỗng, chuyển `status = rejected`.
4. Gọi `create_notification()` gửi thông báo kết quả cho giảng viên chủ khóa.
Nhánh lỗi / ngoại lệ / timeout:
- Không phải Admin → 403 Forbidden.
- Từ chối nhưng để trống lý do → lỗi validation tiếng Việt, giữ nguyên `pending_review`.
- Chuyển trạng thái phi pháp (vd duyệt thẳng từ `draft` không qua `pending_review`) → từ chối.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `courses.Course` (`status`, `rejection_reason`).
- Gọi: `notifications.services.create_notification` (Phát bàn giao T4).
Acceptance:
- Từ chối bắt buộc nhập lý do.
- Duyệt xong khóa hiện công khai trên trang chủ/danh sách.
- Giảng viên nhận thông báo kết quả.
- Chỉ các chuyển trạng thái hợp lệ mới được chấp nhận.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `REQ-COURSE-03`, `create_notification` (Phát T4).
Bằng chứng kiểm tra: Test Admin duyệt/từ chối kèm lý do, test thiếu lý do bị chặn, test non-admin bị 403, test chuyển trạng thái không hợp lệ.
```

---

## Issue 6 — `[COURSE-05] Học thử bài miễn phí (is_preview) & hàm get_published_courses()`

- **Labels:** `module:courses`, `priority:P1`, `type:feature`
- **Milestone:** `Week 4`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-05 (EPIC-COURSE) & contract get_published_courses()
Actor và mục tiêu: Là Học viên chưa mua khóa học, tôi muốn xem thử các bài học miễn phí được giảng viên gắn cờ xem thử để cân nhắc trước khi mua; đồng thời cung cấp hàm get_published_courses() cho module chatbot/UI.
Điều kiện trước / quyền: Khóa học ở trạng thái published; bài học xem thử phải có `is_preview = True`. Backend cưỡng chế quyền truy cập bài học.
Luồng chính (đánh số bước):
1. Người dùng mở trang khóa học đã xuất bản và chọn một bài học có gắn cờ `is_preview = True`.
2. Backend kiểm tra khóa học đang `published` và `lesson.is_preview == True` (hoặc user đã có `Enrollment` hợp lệ).
3. Cho phép xem nội dung bài học xem thử; các bài `is_preview = False` hiển thị trạng thái khóa kèm nút mua khóa học.
4. Cung cấp service `courses/services.py::get_published_courses()` trả danh sách khóa `published` cho Chatbot (Phát T3–T4) và UI (Trang).
Nhánh lỗi / ngoại lệ / timeout:
- Người dùng chưa mua truy cập thẳng URL bài học có `is_preview = False` → backend chặn 403/redirect trang mua khóa học.
- Khóa học chưa `published` và người xem không phải chủ khóa/Admin → 404.
Dữ liệu đọc/ghi, API/event và ownership:
- Đọc/ghi (Nhi): `courses.Course`, `courses.Section`, `courses.Lesson` (`is_preview`).
- Đọc tham chiếu: `learning.Enrollment` (Trang).
- API/service bàn giao: `get_published_courses()`.
Acceptance:
- Chỉ bài được giảng viên đánh dấu «xem thử» (`is_preview=True`) mới xem được khi chưa mua.
- Bài còn lại hiện nút mua.
- Truy cập thẳng đường dẫn bài không xem thử khi chưa mua thì bị chặn ở backend.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `courses` models (T1–T2), `learning.Enrollment` (Trang cuối T2).
Bằng chứng kiểm tra: Unit/integration test cho khách và học viên chưa mua mở bài `is_preview=True` (200) và truy cập thẳng bài `is_preview=False` (bị chặn), test `get_published_courses()` chỉ trả khóa `published`.
```

---

## Issue 7 — `[AI-06][RADAR-01] AI sinh quiz, tóm tắt bài học & gắn chủ đề (Topic) cho câu hỏi`

- **Labels:** `module:courses`, `priority:P1`, `type:feature`
- **Milestone:** `Week 5`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-AI-06 (EPIC-AI), REQ-RADAR-01 (EPIC-RADAR)
Actor và mục tiêu: Là Giảng viên, tôi muốn AI sinh quiz (5 câu trắc nghiệm kèm đáp án đúng, tự gán Topic) và đoạn tóm tắt từ nội dung bài học, đồng thời chỉnh sửa và duyệt trước khi xuất bản để tiết kiệm thời gian soạn bài.
Điều kiện trước / quyền: User là Giảng viên chủ khóa học (`course.instructor == request.user`); bài học có nội dung hợp lệ; gọi qua `core.ai_service.ask_ai`.
Luồng chính (đánh số bước):
1. Giảng viên bấm «Tạo bằng AI» tại trang quản lý bài học/quiz.
2. Backend xác thực ownership khóa học, kiểm tra quiz/tóm tắt AI đã tồn tại trong CSDL chưa (nếu đã có thì trả bản đã lưu, không gọi lại AI).
3. Chỉ gửi context tối thiểu của bài học và danh sách `Topic` của khóa qua `ask_ai()`.
4. Lưu bản nháp (`is_published=False`, `is_ai_generated=True`) gồm đoạn tóm tắt và 5 câu trắc nghiệm (`Question`, `Choice`, tự gán `Question.topic`).
5. Giảng viên xem lại, chỉnh sửa nội dung câu hỏi/đáp án/topic rồi bấm xuất bản (`is_published=True`).
Nhánh lỗi / ngoại lệ / timeout:
- Không phải giảng viên chủ khóa → 403 Forbidden.
- `ask_ai()` lỗi/timeout/hết quota hoặc trả JSON sai định dạng → hiển thị thông báo fallback thân thiện, không tạo dữ liệu rác, cho phép giảng viên nhập tay.
- Bấm «Tạo bằng AI» lặp lại khi đã sinh → đọc từ CSDL, không gọi AI lần nữa.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `courses.Lesson` (tóm tắt), `courses.Topic`, `courses.Quiz`, `courses.Question`, `courses.Choice`.
- Gọi service: `core.ai_service.ask_ai` (Phát bàn giao cuối T3).
Acceptance:
- Nút «Tạo bằng AI» sinh 5 câu trắc nghiệm kèm đáp án đúng và đoạn tóm tắt, tự gán `Topic` cho từng câu.
- `Topic` thuộc `Course`; `Question.topic` cho phép trống.
- Giảng viên chỉnh sửa được câu hỏi, đáp án và topic trước khi xuất bản.
- Kết quả lưu vào CSDL, bấm lại không gọi AI lần nữa.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `core.ai_service.ask_ai` (Phát cuối T3), `courses` models (T1–T2).
Bằng chứng kiểm tra: Test mock `ask_ai` sinh 5 câu + topic + tóm tắt ở trạng thái nháp, test bấm lại không gọi AI lần 2, test fallback khi AI lỗi, test chặn user không phải chủ khóa.
```

---

## Issue 8 — `[COURSE-06] Hỏi đáp (Q&A) dưới mỗi bài học và đánh dấu đã giải quyết`

- **Labels:** `module:courses`, `priority:P2`, `type:feature`
- **Milestone:** `Week 6`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-06 (EPIC-COURSE)
Actor và mục tiêu: Là Học viên đã mua khóa học, tôi muốn đặt câu hỏi dưới mỗi bài học để được giảng viên chủ khóa giải đáp và đánh dấu đã giải quyết.
Điều kiện trước / quyền: Chỉ học viên đã có `Enrollment` hiệu lực với khóa học hoặc giảng viên chủ khóa mới được đặt câu hỏi và trả lời.
Luồng chính (đánh số bước):
1. Học viên đã mua mở bài học và gửi câu hỏi thảo luận.
2. Backend kiểm tra quyền (`Enrollment` active hoặc `course.instructor == request.user`) và validate nội dung không rỗng.
3. Lưu câu hỏi/câu trả lời vào CSDL và gọi `create_notification()` thông báo cho giảng viên (khi có câu hỏi mới) hoặc người hỏi (khi có câu trả lời mới).
4. Giảng viên chủ khóa đánh dấu câu hỏi `is_resolved = True` khi đã giải đáp xong.
Nhánh lỗi / ngoại lệ / timeout:
- Người chưa mua khóa học hoặc giảng viên khóa khác gửi câu hỏi/trả lời → 403 Forbidden.
- Người không phải chủ khóa cố đánh dấu `is_resolved` → 403 Forbidden.
- Nội dung rỗng/quá dài → báo lỗi validation tiếng Việt.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): model Q&A bài học trong `courses`.
- Đọc/gọi: `learning.Enrollment` (Trang), `notifications.services.create_notification` (Phát bàn giao T4).
Acceptance:
- Chỉ học viên đã mua và giảng viên chủ khóa được hỏi và trả lời.
- Giảng viên đánh dấu câu hỏi đã giải quyết.
- Có thông báo khi có câu trả lời mới.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Trang hoặc Phát | Dependency: `learning.Enrollment` (Trang T2), `create_notification` (Phát T4).
Bằng chứng kiểm tra: Test học viên đã mua hỏi + giảng viên trả lời + thông báo được tạo, test đánh dấu đã giải quyết, test user chưa mua bị chặn 403.
```

---

## Issue 9 — `[AI-07] Flashcard AI từ bài học và ôn tập lặp lại ngắt quãng`

- **Labels:** `module:courses`, `priority:P2`, `type:feature`
- **Milestone:** `Week 6`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-AI-07 (EPIC-AI)
Actor và mục tiêu: Là Học viên, tôi muốn ôn tập bằng bộ flashcard 8–10 thẻ hỏi–đáp do AI sinh từ bài học và hiển thị lại theo lịch lặp lại ngắt quãng (spaced repetition).
Điều kiện trước / quyền: Học viên có quyền học bài đó (`Enrollment` hiệu lực) hoặc giảng viên chủ khóa sinh/duyệt bộ thẻ bài học; gọi qua `core.ai_service.ask_ai`.
Luồng chính (đánh số bước):
1. Hệ thống/giảng viên sinh 8–10 thẻ hỏi–đáp từ nội dung bài học qua `ask_ai()` và lưu vào CSDL để tái sử dụng.
2. Học viên mở mục ôn tập flashcard: backend chỉ truy vấn các thẻ đến hạn (`next_review_at <= timezone.now()` hoặc chưa ôn lần nào) của chính `request.user`.
3. Học viên lật thẻ và đánh giá mức độ nhớ (quên / nhớ vừa / nhớ tốt).
4. Service cập nhật khoảng cách ôn tập và `next_review_at` tương ứng (nhớ tốt → giãn xa hơn; quên → rút ngắn để hiện sớm hơn).
Nhánh lỗi / ngoại lệ / timeout:
- Học viên chưa mua khóa học → 403 Forbidden.
- AI timeout/hết quota khi sinh thẻ → trả thông báo fallback rõ ràng, không làm lỗi trang học bài.
- Không có thẻ nào đến hạn → hiển thị trạng thái hoàn thành ôn tập thân thiện.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): model `Flashcard` & trạng thái ôn tập theo học viên (`next_review_at`, `interval`/`ease`) trong `courses`.
- Đọc/gọi: `core.ai_service.ask_ai` (Phát), `learning.Enrollment` (Trang); cung cấp dữ liệu mức nhớ flashcard để Trang gộp tính `get_topic_mastery` (`REQ-RADAR-03`).
Acceptance:
- AI sinh 8–10 thẻ hỏi–đáp mỗi bài và lưu CSDL.
- Mỗi thẻ theo học viên có `next_review_at`.
- Thẻ nhớ tốt có khoảng cách hiện lại dài hơn, thẻ quên hiện sớm hơn.
- Chỉ hiện thẻ đến hạn.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: `ask_ai` (Phát T3), `learning.Enrollment` (Trang T2).
Bằng chứng kiểm tra: Test sinh 8–10 thẻ (mock AI), test thuật toán cập nhật `next_review_at` cho nhánh nhớ tốt vs quên, test chỉ trả thẻ đến hạn và đúng ownership học viên.
```

---

## Issue 10 — `[INSTR-01][INSTR-02][INSTR-03] Dashboard giảng viên, thu nhập 70% & yêu cầu rút tiền`

- **Labels:** `module:courses`, `priority:P2`, `type:feature`
- **Milestone:** `Week 8`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-INSTR-01, REQ-INSTR-02, REQ-INSTR-03 (EPIC-INSTR)
Actor và mục tiêu: Là Giảng viên, tôi muốn xem thống kê từng khóa của mình, được ghi nhận 70% doanh thu khi đơn thanh toán thành công và gửi yêu cầu rút tiền để Admin xét duyệt.
Điều kiện trước / quyền: Giảng viên chỉ xem được dữ liệu các khóa do chính mình sở hữu (`course.instructor == request.user`); chỉ Admin được duyệt/từ chối `PayoutRequest`. Mọi thao tác số dư dùng `transaction.atomic()` và `select_for_update()`.
Luồng chính (đánh số bước):
1. Khi nhận signal `order_paid` (từ `payments` của Hiếu), listener ghi nhận `InstructorEarning` bằng 70% doanh thu từng khóa trong đơn theo cơ chế idempotent (1 `order_item` chỉ ghi đúng 1 lần). Khi đơn bị hoàn tiền, thu hồi khoản thu nhập tương ứng.
2. Giảng viên mở Dashboard: xem số học viên, doanh thu, điểm đánh giá trung bình theo từng khóa của mình và số dư khả dụng.
3. Giảng viên tạo `PayoutRequest` với số tiền `<= số dư khả dụng` (trạng thái mặc định `pending`).
4. Admin duyệt (`approved`) hoặc từ chối (`rejected`, bắt buộc nhập lý do) trong transaction có khóa dòng; số dư được trừ đúng 1 lần.
Nhánh lỗi / ngoại lệ / timeout:
- Signal `order_paid` phát lặp → unique constraint / idempotency chặn ghi trùng `InstructorEarning`.
- Giảng viên yêu cầu rút vượt số dư khả dụng hoặc số tiền `<= 0` → từ chối với lỗi validation tiếng Việt.
- Admin từ chối mà không nhập lý do, hoặc duyệt lại yêu cầu đã xử lý → chặn chuyển trạng thái không hợp lệ.
- Giảng viên cố xem khóa/thu nhập của người khác → 403 / query scoped theo `request.user`.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `InstructorEarning`, `PayoutRequest`.
- Đọc/lắng nghe: signal `payments.signals.order_paid` & trạng thái hoàn tiền (Hiếu/Trang), `learning.Enrollment` & đánh giá khóa học (Trang).
Acceptance:
- Dashboard hiện số học viên, doanh thu, điểm đánh giá trung bình từng khóa và chỉ thấy khóa của mình (`REQ-INSTR-01`).
- Nhận `order_paid` ghi `InstructorEarning` = 70% doanh thu, idempotent khi signal lặp, thu hồi khi đơn hoàn tiền (`REQ-INSTR-02`).
- Không cho rút quá số dư khả dụng; trạng thái `pending`/`approved`/`rejected` (từ chối kèm lý do); số dư trừ đúng 1 lần (`REQ-INSTR-03`).
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Hiếu | Dependency: `order_paid` (Hiếu T5), `Enrollment`/Review & luồng hoàn tiền (Trang).
Bằng chứng kiểm tra: Test idempotency khi bắn `order_paid` 2 lần, test thu hồi earning khi refund, test chặn rút quá số dư, test Admin duyệt trừ tiền đúng 1 lần và từ chối bắt buộc lý do, test scope quyền giảng viên.
```

---

## Issue 11 — `[RADAR-06] Sinh quiz ôn tập đúng chủ đề yếu (generate_review_quiz)`

- **Labels:** `module:courses`, `priority:P2`, `type:feature`
- **Milestone:** `Week 9`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-RADAR-06 (EPIC-RADAR)
Actor và mục tiêu: Là Học viên, tôi muốn hệ thống sinh bài quiz ôn tập 5 câu tập trung đúng vào chủ đề (Topic) tôi đang yếu để cải thiện nhanh điểm nắm vững trên biểu đồ Radar.
Điều kiện trước / quyền: Học viên đã đăng nhập và có `Enrollment` hiệu lực với khóa học chứa `topic`; backend xác minh quyền trước khi lấy câu hỏi hoặc gọi `ask_ai`.
Luồng chính (đánh số bước):
1. Học viên bấm «Ôn vùng yếu» cho một `Topic` trên trang Radar (hoặc view gọi `generate_review_quiz(user, topic)`).
2. Service kiểm tra `Enrollment` của `user` đối với `topic.course`.
3. Ưu tiên lấy các câu hỏi thuộc `topic` mà `user` chưa làm (dựa trên lịch sử `QuizAttempt`/`AttemptAnswer`); nếu thiếu mới sinh bổ sung qua `ask_ai()` và lưu vào CSDL để không gọi lại AI lần sau.
4. Trả về quiz ôn tập gồm 5 câu hỏi của `topic` đó.
5. Khi học viên nộp bài làm xong, kết quả được ghi nhận để điểm `get_topic_mastery(user, course)` trên Radar cập nhật ngay.
Nhánh lỗi / ngoại lệ / timeout:
- Học viên chưa mua khóa học hoặc `topic` không tồn tại → 403/404.
- Bấm tạo lại khi đã có sẵn bộ câu ôn phù hợp trong CSDL → dùng lại dữ liệu CSDL, không gọi AI lặp.
- AI lỗi/timeout khi cần sinh câu bổ sung → fallback sang ngân hàng câu hỏi sẵn có của `topic` trong CSDL.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `courses.Quiz`, `courses.Question`, `courses.Choice` (câu hỏi ôn tập gắn `topic`).
- Đọc/tích hợp: `QuizAttempt`/`AttemptAnswer` & `get_topic_mastery` (Trang — `REQ-RADAR-02..04`), `core.ai_service.ask_ai` (Phát).
Acceptance:
- Hàm `generate_review_quiz(user, topic)` trả 5 câu cho đúng `topic` được chọn, ưu tiên câu học viên chưa làm.
- Lưu vào CSDL để không gọi lại AI.
- Làm xong quiz ôn tập thì điểm `topic` trên Radar cập nhật.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Trang | Dependency: `QuizAttempt`/`get_topic_mastery` (Trang T4–T8), `ask_ai` (Phát T3).
Bằng chứng kiểm tra: Test ưu tiên câu chưa làm, test lưu CSDL không gọi lại AI, test chặn user chưa enroll, test điểm mastery cập nhật sau khi hoàn thành bài ôn.
```

---

## Issue 12 — `[COURSE-07] Bài tập theo chương, giảng viên chấm điểm & AI nhận xét sơ bộ`

- **Labels:** `module:courses`, `priority:P3`, `type:feature`
- **Milestone:** `Week 9`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-07 (EPIC-COURSE)
Actor và mục tiêu: Là Giảng viên, tôi muốn giao bài tập cho từng chương, chấm điểm bài nộp của học viên và xem gợi ý «AI nhận xét sơ bộ» để tham khảo (chỉ triển khai khi P1 và P2 đã hoàn tất).
Điều kiện trước / quyền: Giảng viên chủ khóa tạo bài tập và chấm điểm; chỉ học viên có `Enrollment` hiệu lực được nộp bài trước hạn; AI tuyệt đối không tự chấm điểm cuối.
Luồng chính (đánh số bước):
1. Giảng viên chủ khóa tạo bài tập gắn với `Section` (mô tả yêu cầu, hạn nộp, thang điểm).
2. Học viên đã mua khóa nộp bài bằng văn bản hoặc tệp hợp lệ trước hạn nộp.
3. Giảng viên mở bài nộp, có thể bấm «AI nhận xét sơ bộ» (chỉ hiển thị với giảng viên) để `ask_ai()` gợi ý ưu/nhược điểm tham khảo.
4. Giảng viên trực tiếp nhập điểm chính thức và nhận xét cuối cùng rồi lưu kết quả.
Nhánh lỗi / ngoại lệ / timeout:
- Học viên nộp quá hạn, sai định dạng/dung lượng tệp, hoặc chưa mua khóa → từ chối kèm thông báo rõ ràng.
- Học viên truy cập endpoint «AI nhận xét sơ bộ» hoặc bài nộp của học viên khác → 403 Forbidden.
- AI lỗi/timeout → giảng viên vẫn chấm điểm thủ công bình thường.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): model `Assignment`, `AssignmentSubmission` trong `courses`.
- Đọc/gọi: `learning.Enrollment` (Trang), `core.ai_service.ask_ai` (Phát).
Acceptance:
- Học viên nộp văn bản hoặc tệp hợp lệ trước hạn.
- Giảng viên chấm điểm và nhận xét.
- Nút «AI nhận xét sơ bộ» chỉ giảng viên thấy và chỉ là gợi ý tham khảo, không tự chấm điểm.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: Hoàn tất P1/P2 (rà soát cuối T5), `Enrollment` (Trang), `ask_ai` (Phát).
Bằng chứng kiểm tra: Test nộp bài đúng hạn vs quá hạn, test học viên không thấy/không gọi được AI nhận xét sơ bộ, test AI không ghi điểm chính thức khi giảng viên chưa chấm.
```

---

## Issue 13 — `[COURSE-08] Lớp học live & lệnh nhắc lịch qua email (send_live_reminders)`

- **Labels:** `module:courses`, `priority:P3`, `type:feature`
- **Milestone:** `Week 9`
- **Assignee:** `@nhi150807-blip`

```text
REQ / issue: REQ-COURSE-08 (EPIC-COURSE)
Actor và mục tiêu: Là Giảng viên, tôi muốn đặt lịch lớp học live (Google Meet/Zoom) cho học viên đã mua khóa học và gửi email nhắc trước giờ học 30 phút (chỉ triển khai khi P1 và P2 đã hoàn tất).
Điều kiện trước / quyền: Chỉ giảng viên chủ khóa được tạo/sửa lịch `LiveSession`; chỉ học viên có `Enrollment` hiệu lực (và chủ khóa/Admin) mới thấy lịch và link «Tham gia».
Luồng chính (đánh số bước):
1. Giảng viên chủ khóa tạo `LiveSession` gồm `course`, tiêu đề, `start_time`, link Google Meet hoặc Zoom hợp lệ.
2. Học viên đã mua khóa học xem lịch buổi live sắp tới và nút «Tham gia».
3. Management command `python manage.py send_live_reminders` quét các buổi live sắp bắt đầu trong khoảng 30 phút tới chưa gửi nhắc (`reminder_sent=False`), gửi email nhắc cho danh sách học viên đã mua và đánh dấu đã gửi để không gửi trùng.
Nhánh lỗi / ngoại lệ / timeout:
- Người chưa mua khóa học xem trang khóa học hoặc gọi URL buổi live → không trả về link Meet/Zoom (403).
- Chạy `send_live_reminders` nhiều lần liên tiếp → cờ/log idempotent bảo đảm mỗi học viên không bị nhận email nhắc trùng cho cùng buổi live.
- Lỗi SMTP của một email lẻ → ghi log lỗi và tiếp tục gửi cho các học viên còn lại.
Dữ liệu đọc/ghi, API/event và ownership:
- Ghi (Nhi): `courses.LiveSession` và command `courses/management/commands/send_live_reminders.py`.
- Đọc/gọi: `learning.Enrollment` (Trang), dịch vụ gửi thông báo/email (Phát).
Acceptance:
- Lịch gồm khóa, giờ bắt đầu, link Google Meet hoặc Zoom.
- Chỉ học viên đã mua thấy lịch và nút «Tham gia».
- Email nhắc trước 30 phút qua lệnh `send_live_reminders` chạy theo lịch, không gửi trùng khi chạy lặp.
Owner / reviewer / dependency: Owner: Nhi | Reviewer: Phát | Dependency: Hoàn tất P1/P2 (rà soát cuối T5), `Enrollment` (Trang), cấu hình email/notification (Phát).
Bằng chứng kiểm tra: Test ẩn link Meet/Zoom với user chưa mua, test `send_live_reminders` gửi đúng cửa sổ 30 phút và chạy lần 2 không gửi trùng.
```
