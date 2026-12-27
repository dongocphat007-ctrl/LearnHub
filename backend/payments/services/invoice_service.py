from io import BytesIO
import unicodedata

from django.core.exceptions import PermissionDenied, ValidationError
from django.utils import timezone
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from orders.models import Order
from payments.services.reconciliation_service import is_admin_user


def _ascii_safe(text: str) -> str:
    """Transliterate Vietnamese text to clean ASCII for built-in Helvetica PDF font."""
    normalized = (
        str(text or "")
        .replace("đ", "d")
        .replace("Đ", "D")
    )
    decomposed = unicodedata.normalize("NFKD", normalized)
    return "".join(ch for ch in decomposed if not unicodedata.combining(ch)).encode(
        "ascii", "ignore"
    ).decode("ascii")


def _format_vnd(amount) -> str:
    return f"{int(amount):,} VND".replace(",", ".")


def can_download_invoice(user, order: Order) -> bool:
    """REQ-PAY-08: Only order owner or Admin can download invoice PDF."""
    return bool(
        user
        and user.is_authenticated
        and (order.user_id == user.pk or is_admin_user(user))
    )


def generate_invoice_pdf(order: Order, actor) -> bytes:
    """
    REQ-PAY-08: Generate an invoice PDF for a PAID order.
    - Enforces owner or Admin permission (PermissionDenied -> 403).
    - Enforces `order.status == Order.Status.PAID` (ValidationError -> 400).
    - Includes order_code, courses, snapshot prices, discounts, total, and paid_at.
    """
    if not can_download_invoice(actor, order):
        raise PermissionDenied("Bạn không có quyền tải hóa đơn của đơn hàng này.")

    if order.status != Order.Status.PAID:
        raise ValidationError(
            "Chỉ có thể xuất hóa đơn PDF cho đơn hàng đã thanh toán."
        )

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 50

    pdf.setTitle(f"LearnHub Invoice {order.order_code}")
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(50, y, "LEARNHUB - HOA DON THANH TOAN")
    y -= 28

    pdf.setFont("Helvetica", 11)
    paid_at_str = (
        timezone.localtime(order.paid_at).strftime("%d/%m/%Y %H:%M")
        if order.paid_at
        else "N/A"
    )
    pdf.drawString(50, y, f"Ma don hang: {_ascii_safe(order.order_code)}")
    y -= 18
    pdf.drawString(50, y, f"Hoc vien: {_ascii_safe(order.user.email)}")
    y -= 18
    pdf.drawString(50, y, f"Ngay thanh toan: {paid_at_str}")
    y -= 18
    pdf.drawString(50, y, "Trang thai: DA THANH TOAN (PAID)")
    y -= 26

    pdf.line(50, y, width - 50, y)
    y -= 20

    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(50, y, "Khoa hoc")
    pdf.drawRightString(width - 150, y, "Gia goc")
    pdf.drawRightString(width - 50, y, "Gia mua")
    y -= 14
    pdf.line(50, y, width - 50, y)
    y -= 18

    pdf.setFont("Helvetica", 10)
    for item in order.items.all():
        if y < 120:
            pdf.showPage()
            y = height - 50
            pdf.setFont("Helvetica", 10)
        title = _ascii_safe(item.course_title_snapshot)[:52]
        pdf.drawString(50, y, title)
        pdf.drawRightString(width - 150, y, _format_vnd(item.original_price_snapshot))
        pdf.drawRightString(width - 50, y, _format_vnd(item.unit_price_snapshot))
        y -= 18

    y -= 8
    pdf.line(50, y, width - 50, y)
    y -= 20

    pdf.setFont("Helvetica", 11)
    pdf.drawRightString(width - 160, y, "Tam tinh:")
    pdf.drawRightString(width - 50, y, _format_vnd(order.subtotal_amount))
    y -= 18

    if order.voucher_discount_amount > 0:
        voucher_label = f"Giam voucher ({_ascii_safe(order.voucher.code)}):" if order.voucher_id else "Giam voucher:"
        pdf.drawRightString(width - 160, y, voucher_label)
        pdf.drawRightString(width - 50, y, f"-{_format_vnd(order.voucher_discount_amount)}")
        y -= 18

    if order.edu_discount_amount > 0:
        pdf.drawRightString(width - 160, y, "Hoc bong .edu.vn:")
        pdf.drawRightString(width - 50, y, f"-{_format_vnd(order.edu_discount_amount)}")
        y -= 18

    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawRightString(width - 160, y, "TONG THANH TOAN:")
    pdf.drawRightString(width - 50, y, _format_vnd(order.total_amount))

    pdf.showPage()
    pdf.save()
    return buffer.getvalue()
