# Quyết định nhóm cần chốt

Không để AI hoặc thành viên tự suy đoán các điểm xung đột. Nhóm trưởng ghi người quyết định, ngày, lựa chọn, lý do và REQ bị ảnh hưởng.

| ID | Mâu thuẫn/thiếu thống nhất | Ảnh hưởng | Trạng thái/đề nghị |
|---|---|---|---|
| DEC-001 | Kế hoạch tuần nói VNPay/MoMo/VietQR; SRS EPIC-PAY và REQ-PAY-02/09 nói SePay. | Provider, credentials, webhook, sandbox và demo T4–5. | Chưa chốt; chưa tích hợp provider thật. |
| DEC-002 | Lịch và SRS có T1–T10; mục GitHub cũ ghi milestone Week 1–8. | Issue tracking. | Đề nghị 10 milestone để khớp timeline; Phát xác nhận. |
| DEC-003 | Tài liệu mô tả Django/PostgreSQL; thư mục code LearnHub hiện chỉ có frontend. | Cách chạy end-to-end/API/demo. | Chưa chốt; không coi backend là đã có. |
| DEC-004 | Kế hoạch ghi Gemini hoặc OpenAI; SRS không chọn provider/model. | Quota, chi phí, secrets, privacy/fallback. | Chưa chốt; dùng abstraction, không commit key. |
| DEC-005 | Kế hoạch ghi tổng 32 chức năng nhưng bảng truy vết ghi 33; SRS có 71 REQ (34 Must, 32 Should, 5 Could). | Scope và nghiệm thu. | Dùng REQ ID làm trace; nhóm sửa tổng số sau khi chốt. |

## Mẫu decision record

```text
ID:
Câu hỏi:
Người chốt / ngày:
Lựa chọn và lý do:
Tác động tới REQ, tuần, code và demo:
Ngày áp dụng:
```
