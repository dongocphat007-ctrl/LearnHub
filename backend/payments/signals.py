from django.dispatch import Signal

# Contract signal bàn giao ở Tuần 5 (REQ-PAY-02):
# Phát sau khi đơn hàng chuyển sang trạng thái `paid` để `learning` (Trang)
# tạo Enrollment và `notifications` (Phát) gửi thông báo.
# Expected kwargs: order, payment
order_paid = Signal()
