# Thiết lập GitHub Project & Quy chuẩn Issue — LearnHub (Tuần 1)

> **Người phụ trách:** Nguyễn Phan Minh Hiếu (`orders`, `payments`)
> **Mục tiêu:** Thiết lập GitHub Project (v2), Labels, Milestones và quy trình liên kết issue ↔ PR cho toàn nhóm 4 người trong 10 tuần.
> **Trạng thái:** Đã tạo GitHub Project (v2) tại **https://github.com/users/sidehieu03-collab/projects/4** với 5 cột Board (`Backlog`, `Ready`, `In Progress`, `In Review`, `Done`) và gắn đủ 11 issues `#11`–`#21` từ `dongocphat007-ctrl/LearnHub`. *(Project hiện để chế độ private mặc định dưới tài khoản `sidehieu03-collab`; có thể chia sẻ cho Phát, Nhi, Trang trong mục Settings → Manage access.)*

---

## 1. Cấu trúc GitHub Project (v2)

- **Tên Project:** `LearnHub — 10-Week Delivery Board`
- **Repository liên kết:** `dongocphat007-ctrl/LearnHub`
- **Cột `Status` (Board View):**
  1. `Backlog` — Issue đã chốt scope, chưa tới tuần triển khai
  2. `Ready` — Đủ điều kiện triển khai trong tuần hiện tại (đã rõ dependency)
  3. `In Progress` — Đang code trên nhánh `feature/<app>-<slug>`
  4. `In Review` — Đã mở PR vào `develop`, chờ thành viên khác review
  5. `Done` — PR đã được approve, merge và có bằng chứng kiểm tra theo DoD

### Custom Fields đề xuất

| Field | Loại | Giá trị |
|---|---|---|
| `Priority` | Single select | `P1 (Must)`, `P2 (Should)`, `P3 (Could)` |
| `Module` | Single select | `accounts`, `courses`, `orders`, `payments`, `learning`, `chatbot`, `notifications`, `ui`, `ops` |
| `Week` | Single select | `T1`, `T2`, `T3`, `T4`, `T5`, `T6`, `T7`, `T8`, `T9`, `T10` |
| `REQ ID` | Text | Ví dụ: `REQ-ORDER-01`, `REQ-PAY-02` |
| `Owner` | Single select | `Phát`, `Nhi`, `Hiếu`, `Trang` |

### Views nên tạo trong Project

1. **Kanban (Board):** Nhóm theo `Status`, lọc theo `Week` hiện tại.
2. **Roadmap 10 tuần (Table):** Nhóm theo `Week`, sắp xếp theo `Priority` (`P1` → `P2` → `P3`).
3. **Theo thành viên (Table):** Nhóm theo `Owner`, giúp họp đầu tuần/cuối tuần rà soát blocker nhanh.
4. **Orders & Payments (Table):** Lọc `Owner = Hiếu` để theo dõi riêng tiến độ `EPIC-ORDER` và `EPIC-PAY`.

---

## 2. Labels chuẩn (phối hợp với Nhi ở Tuần 1)

| Nhóm | Labels |
|---|---|
| Module | `module:accounts`, `module:courses`, `module:orders`, `module:payments`, `module:learning`, `module:chatbot`, `module:notifications`, `module:ui`, `module:ops` |
| Ưu tiên | `priority:P1`, `priority:P2`, `priority:P3` |
| Loại việc | `type:feature`, `type:bug`, `type:docs`, `type:decision`, `type:test` |
| Trạng thái | `status:blocked`, `needs-decision` |

## 3. Milestones (đã cập nhật theo `DEC-002` & `DEC-006`)

Áp dụng đúng **4 milestones** `Week 1` → `Week 4` khớp với lộ trình rút gọn tại `docs/01_ke_hoach_tuan/Ke_hoach_3_tuan_con_lai.md` (`Week 5` → `Week 10` cũ đã được xóa sạch sau khi gộp đủ 44 issues vào `Week 1`–`Week 4`):

- `Week 1` (21/12/2026–27/12/2026): Khởi động repo, môi trường, layout, ERD *(đã hoàn tất)*
- `Week 2` (28/12/2026–03/01/2027): Lõi P1 & bàn giao contract nền (`role_required`, `Enrollment`, `get_published_courses`, `ask_ai`, `order_paid`, `get_progress_percent`)
- `Week 3` (04/01/2027–10/01/2027): Hoàn tất 100% P1 + toàn bộ cụm P2 trọng tâm (AI, Voucher/Ví + `refund_to_wallet`, Q&A, Dashboard giảng viên, Gamification, Chứng chỉ QR)
- `Week 4` (11/01/2027–17/01/2027): Hoàn thiện Radar, Hoàn tiền thông minh, Hóa đơn/Doanh thu & P3 (đóng băng tính năng `14/01`); `15–17/01` regression, báo cáo và demo

---

## 4. Lệnh `gh` CLI (chạy sau khi cài GitHub CLI và `gh auth login`)

```powershell
# 1. Đăng nhập với quyền quản lý repo + project
gh auth login -s project,repo

# 2. Tạo GitHub Project v2 gắn với owner repo
gh project create --owner dongocphat007-ctrl --title "LearnHub — 10-Week Delivery Board"

# 3. Tạo các label thuộc phạm vi Orders & Payments (nếu chưa có)
gh label create "module:orders"   -R dongocphat007-ctrl/LearnHub --color "1D76DB" --description "Cart, Order, Voucher, Promo" --force
gh label create "module:payments" -R dongocphat007-ctrl/LearnHub --color "0E8A16" --description "SePay QR, Webhook, Wallet, Refund, Invoice" --force
gh label create "priority:P1"     -R dongocphat007-ctrl/LearnHub --color "B60205" --description "Must have" --force
gh label create "priority:P2"     -R dongocphat007-ctrl/LearnHub --color "FBCA04" --description "Should have" --force
gh label create "priority:P3"     -R dongocphat007-ctrl/LearnHub --color "C2E0C6" --description "Could have" --force
gh label create "type:feature"    -R dongocphat007-ctrl/LearnHub --color "A2EEEF" --description "New feature" --force
gh label create "type:docs"       -R dongocphat007-ctrl/LearnHub --color "0075CA" --description "Documentation & architecture" --force
gh label create "needs-decision"  -R dongocphat007-ctrl/LearnHub --color "D93F0B" --description "Blocked on team decision log" --force
```

Sau khi tạo Project, tạo các issue trong [week1-hieu-issue-drafts.md](./week1-hieu-issue-drafts.md) và thêm vào Project bằng `gh project item-add <PROJECT_NUMBER> --owner dongocphat007-ctrl --url <ISSUE_URL>`.
