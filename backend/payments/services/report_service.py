from datetime import datetime
from decimal import Decimal
from io import BytesIO
from typing import Optional

from django.db.models import Case, DecimalField, Q, Sum, Value, When
from django.db.models.functions import TruncDay, TruncMonth, TruncWeek
from django.utils import timezone
from openpyxl import Workbook
from openpyxl.styles import Font

from orders.models import Order
from payments.models import Payment


def _parse_date(raw: Optional[str]):
    if not raw:
        return None
    try:
        return datetime.strptime(raw.strip(), "%Y-%m-%d").date()
    except ValueError:
        return None


def filter_payments(
    *,
    status: str = "",
    method: str = "",
    provider: str = "",
    date_from: str = "",
    date_to: str = "",
):
    """
    REQ-PAY-09: Filter Payment records by status, method/provider (SePay or Wallet),
    and optional date range.
    """
    qs = Payment.objects.select_related("order", "order__user").order_by("-created_at")

    normalized_status = (status or "").strip().lower()
    if normalized_status and normalized_status in Payment.Status.values:
        qs = qs.filter(status=normalized_status)

    normalized_method = (method or "").strip().lower()
    if normalized_method == "sepay":
        qs = qs.filter(provider=Payment.Provider.SEPAY)
    elif normalized_method == "wallet":
        qs = qs.filter(Q(method=Payment.Method.WALLET) | Q(provider=Payment.Provider.WALLET))
    elif normalized_method in Payment.Method.values:
        qs = qs.filter(method=normalized_method)

    normalized_provider = (provider or "").strip().lower()
    if normalized_provider and normalized_provider in Payment.Provider.values:
        qs = qs.filter(provider=normalized_provider)

    start_date = _parse_date(date_from)
    if start_date is not None:
        qs = qs.filter(created_at__date__gte=start_date)

    end_date = _parse_date(date_to)
    if end_date is not None:
        qs = qs.filter(created_at__date__lte=end_date)

    return qs


def export_payments_to_xlsx(queryset) -> bytes:
    """REQ-PAY-09: Export filtered Payment queryset to an .xlsx workbook."""
    wb = Workbook()
    ws = wb.active
    ws.title = "Lich su giao dich"

    headers = [
        "ID",
        "Mã đơn hàng",
        "Học viên",
        "Cổng thanh toán",
        "Phương thức",
        "Trạng thái",
        "Số tiền cần thu (VND)",
        "Số tiền thực nhận (VND)",
        "Mã giao dịch cổng",
        "Nội dung chuyển khoản",
        "Thanh toán lúc",
        "Tạo lúc",
    ]
    ws.append(headers)
    for cell in ws[1]:
        cell.font = Font(bold=True)

    for payment in queryset:
        paid_at_str = (
            timezone.localtime(payment.paid_at).strftime("%Y-%m-%d %H:%M:%S")
            if payment.paid_at
            else ""
        )
        created_at_str = timezone.localtime(payment.created_at).strftime("%Y-%m-%d %H:%M:%S")
        ws.append(
            [
                payment.pk,
                payment.order.order_code if payment.order_id else "UNMATCHED",
                payment.order.user.email if payment.order_id else "",
                payment.get_provider_display(),
                payment.get_method_display(),
                payment.get_status_display(),
                int(payment.amount),
                int(payment.received_amount) if payment.received_amount is not None else "",
                payment.provider_transaction_id or "",
                payment.transfer_content or "",
                paid_at_str,
                created_at_str,
            ]
        )

    output = BytesIO()
    wb.save(output)
    return output.getvalue()


def get_revenue_series(
    period: str = "day",
    *,
    date_from: str = "",
    date_to: str = "",
) -> dict:
    """
    REQ-PAY-10: Aggregate revenue by day / week / month for Chart.js.
    Counts only paid orders and explicitly subtracts refunded orders (`net_revenue`).
    """
    normalized_period = (period or "day").strip().lower()
    if normalized_period not in {"day", "week", "month"}:
        normalized_period = "day"

    trunc_map = {
        "day": TruncDay("paid_at"),
        "week": TruncWeek("paid_at"),
        "month": TruncMonth("paid_at"),
    }
    label_fmt_map = {
        "day": "%Y-%m-%d",
        "week": "Tuần %Y-%m-%d",
        "month": "%Y-%m",
    }

    qs = Order.objects.filter(
        status__in=[Order.Status.PAID, Order.Status.REFUNDED],
        paid_at__isnull=False,
    )

    start_date = _parse_date(date_from)
    if start_date is not None:
        qs = qs.filter(paid_at__date__gte=start_date)

    end_date = _parse_date(date_to)
    if end_date is not None:
        qs = qs.filter(paid_at__date__lte=end_date)

    rows = (
        qs.annotate(bucket=trunc_map[normalized_period])
        .values("bucket")
        .annotate(
            gross_revenue=Sum("total_amount"),
            refunded_amount=Sum(
                Case(
                    When(status=Order.Status.REFUNDED, then="total_amount"),
                    default=Value(Decimal("0")),
                    output_field=DecimalField(max_digits=12, decimal_places=0),
                )
            ),
        )
        .order_by("bucket")
    )

    labels = []
    gross_series = []
    refunded_series = []
    net_series = []

    total_gross = Decimal("0")
    total_refunded = Decimal("0")

    for row in rows:
        bucket_dt = row["bucket"]
        if bucket_dt is None:
            continue
        local_dt = timezone.localtime(bucket_dt) if timezone.is_aware(bucket_dt) else bucket_dt
        gross = Decimal(row["gross_revenue"] or 0)
        refunded = Decimal(row["refunded_amount"] or 0)
        net = gross - refunded

        labels.append(local_dt.strftime(label_fmt_map[normalized_period]))
        gross_series.append(int(gross))
        refunded_series.append(int(refunded))
        net_series.append(int(net))

        total_gross += gross
        total_refunded += refunded

    return {
        "period": normalized_period,
        "labels": labels,
        "gross_revenue": gross_series,
        "refunded_amount": refunded_series,
        "net_revenue": net_series,
        "totals": {
            "gross_revenue": int(total_gross),
            "refunded_amount": int(total_refunded),
            "net_revenue": int(total_gross - total_refunded),
            "paid_orders_count": qs.filter(status=Order.Status.PAID).count(),
            "refunded_orders_count": qs.filter(status=Order.Status.REFUNDED).count(),
        },
    }
