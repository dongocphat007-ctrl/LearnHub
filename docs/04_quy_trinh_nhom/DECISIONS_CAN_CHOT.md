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

## Mẫu decision record

```text
ID:
Câu hỏi:
Người chốt / ngày:
Lựa chọn và lý do:
Tác động tới REQ, tuần, code và demo:
Ngày áp dụng:
```
