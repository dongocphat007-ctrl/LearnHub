from decimal import Decimal, InvalidOperation
import json
import os
import secrets

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from orders.models import Order
from orders.services.order_service import expire_order_if_overdue
from payments.models import Payment, PaymentReconciliationLog
from payments.services.invoice_service import generate_invoice_pdf
from payments.services.reconciliation_service import (
    approve_reconciliation,
    is_admin_user,
    reject_reconciliation,
)
from payments.services.report_service import (
    export_payments_to_xlsx,
    filter_payments,
    get_revenue_series,
)
from payments.services.wallet_service import (
    build_vietqr_url,
    create_topup_request,
    get_or_create_wallet,
    pay_order_with_wallet,
)
from payments.services.webhook_service import (
    process_sepay_webhook,
    verify_sepay_api_key,
)


def _extract_error_message(exc: ValidationError) -> str:
    if hasattr(exc, "messages") and exc.messages:
        return " ".join(str(msg) for msg in exc.messages)
    return str(exc)


@csrf_exempt
@require_POST
def sepay_webhook_view(request):
    """REQ-PAY-02/03/05: Real SePay webhook endpoint secured by Authorization: Apikey <key>."""
    auth_header = request.headers.get("Authorization", "")
    if not verify_sepay_api_key(auth_header):
        return JsonResponse(
            {"success": False, "error": "Invalid or missing SePay API key."},
            status=401,
        )

    try:
        payload = json.loads(request.body.decode("utf-8") or "{}")
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({"success": False, "error": "Invalid JSON body."}, status=400)

    try:
        result = process_sepay_webhook(payload)
    except ValidationError as exc:
        return JsonResponse(
            {"success": False, "error": _extract_error_message(exc)},
            status=400,
        )

    return JsonResponse(
        {
            "success": True,
            "status": result.get("status", "processed"),
        },
        status=200,
    )


@login_required
@require_POST
def simulate_sepay_webhook_view(request):
    """
    REQ-PAY-04: Local/demo webhook simulator.
    Strictly disabled (HTTP 404) when settings.DEBUG is False.
    Calls the exact same `process_sepay_webhook` function as the real webhook.
    """
    if not settings.DEBUG:
        raise Http404("Not found.")

    code = request.POST.get("code", "").strip()
    raw_amount = request.POST.get("amount", "").strip()
    tx_id = request.POST.get("tx_id", "").strip() or f"SIM-{secrets.token_hex(6).upper()}"
    next_url = request.POST.get("next", "").strip()

    try:
        amount = Decimal(raw_amount)
    except (InvalidOperation, ValueError):
        if request.headers.get("Accept") == "application/json":
            return JsonResponse({"success": False, "error": "Số tiền không hợp lệ."}, status=400)
        messages.error(request, "Số tiền giả lập không hợp lệ.")
        return redirect(next_url or "payments:wallet")

    payload = {
        "id": tx_id,
        "gateway": "SimulatedBank",
        "transactionDate": timezone.localtime().strftime("%Y-%m-%d %H:%M:%S"),
        "accountNumber": getattr(settings, "SEPAY_ACCOUNT_NUMBER", "0000000000"),
        "code": code,
        "content": f"{code} chuyen khoan gia lap",
        "transferType": "in",
        "description": f"Simulated transfer {code}",
        "transferAmount": int(amount),
        "referenceCode": f"SIMREF{secrets.token_hex(4).upper()}",
    }

    try:
        result = process_sepay_webhook(payload)
    except ValidationError as exc:
        error_msg = _extract_error_message(exc)
        if request.headers.get("Accept") == "application/json":
            return JsonResponse({"success": False, "error": error_msg}, status=400)
        messages.error(request, error_msg)
        return redirect(next_url or "payments:wallet")

    if request.headers.get("Accept") == "application/json":
        return JsonResponse(
            {"success": True, "status": result.get("status"), "tx_id": tx_id},
            status=200,
        )

    messages.success(
        request,
        f"Đã chạy giả lập webhook SePay (tx={tx_id}, kết quả: {result.get('status')}).",
    )
    return redirect(next_url or "payments:wallet")


@login_required
def reconciliation_list_view(request):
    """REQ-PAY-03: Admin-only reconciliation queue for mismatched or unmatched transfers."""
    if not is_admin_user(request.user):
        raise PermissionDenied("Chỉ Quản trị viên mới được truy cập trang đối soát.")

    flagged_payments = (
        Payment.objects.filter(status=Payment.Status.NEEDS_RECONCILIATION)
        .select_related("order", "order__user")
        .prefetch_related("reconciliation_logs__actor")
        .order_by("-created_at")
    )
    recent_logs = (
        PaymentReconciliationLog.objects.select_related("payment", "payment__order", "actor")
        .order_by("-created_at")[:25]
    )
    candidate_orders = Order.objects.filter(
        status__in=[Order.Status.PENDING, Order.Status.NEEDS_RECONCILIATION, Order.Status.EXPIRED]
    ).order_by("-created_at")[:50]

    return render(
        request,
        "payments/reconciliation_list.html",
        {
            "flagged_payments": flagged_payments,
            "recent_logs": recent_logs,
            "candidate_orders": candidate_orders,
        },
    )


@login_required
@require_POST
def reconciliation_action_view(request, payment_id):
    """REQ-PAY-03: Admin approve/reject action with audit logging."""
    if not is_admin_user(request.user):
        raise PermissionDenied("Chỉ Quản trị viên mới được xử lý đối soát.")

    payment = get_object_or_404(Payment, pk=payment_id)
    action = request.POST.get("action", "").strip().lower()
    note = request.POST.get("note", "").strip()
    target_order_code = request.POST.get("target_order_code", "").strip()

    target_order = None
    if target_order_code:
        target_order = Order.objects.filter(order_code__iexact=target_order_code).first()
        if target_order is None:
            messages.error(request, f"Không tìm thấy đơn hàng {target_order_code}.")
            return redirect("payments:reconciliation_list")

    try:
        if action == "approve":
            approve_reconciliation(
                payment,
                request.user,
                note=note,
                target_order=target_order,
            )
            messages.success(request, f"Đã xác nhận đối soát cho giao dịch #{payment.pk}.")
        elif action == "reject":
            reject_reconciliation(payment, request.user, note=note)
            messages.info(request, f"Đã từ chối giao dịch #{payment.pk}.")
        else:
            messages.error(request, "Hành động đối soát không hợp lệ.")
    except ValidationError as exc:
        messages.error(request, _extract_error_message(exc))

    return redirect("payments:reconciliation_list")


@login_required
def wallet_view(request):
    """REQ-PAY-05: Learner wallet balance, top-up request (NAP...), and transaction ledger."""
    wallet = get_or_create_wallet(request.user)
    if request.method == "POST":
        raw_amount = request.POST.get("amount", "").strip()
        try:
            amount = Decimal(raw_amount)
            topup = create_topup_request(request.user, amount)
            messages.success(
                request,
                f"Đã tạo lệnh nạp {topup.amount:,} VND với nội dung chuyển khoản {topup.topup_code}.",
            )
            return redirect("payments:wallet")
        except (InvalidOperation, ValueError):
            messages.error(request, "Số tiền nạp không hợp lệ.")
        except ValidationError as exc:
            messages.error(request, _extract_error_message(exc))

    topups = list(wallet.topups.order_by("-created_at")[:15])
    topup_rows = [
        {
            "topup": topup,
            "qr_url": build_vietqr_url(topup.amount, topup.topup_code),
        }
        for topup in topups
    ]
    transactions = wallet.transactions.select_related("order", "payment").order_by("-created_at")[:30]

    return render(
        request,
        "payments/wallet.html",
        {
            "wallet": wallet,
            "topup_rows": topup_rows,
            "transactions": transactions,
            "debug_mode": settings.DEBUG,
        },
    )


@login_required
def order_payment_view(request, order_code):
    """
    REQ-PAY-01: Dedicated VietQR payment page for a user's own Order.
    Ensures a pending SePay Payment exists when order is pending and not expired,
    displays QR code, bank account info, exact amount, alphanumeric order_code,
    and polls status automatically.
    """
    order = get_object_or_404(
        Order.objects.prefetch_related("items", "payments"),
        order_code=order_code,
        user=request.user,
    )
    expire_order_if_overdue(order)

    pending_payment = None
    if order.status == Order.Status.PENDING:
        pending_payment = (
            Payment.objects.filter(
                order=order,
                provider=Payment.Provider.SEPAY,
                status=Payment.Status.PENDING,
            )
            .order_by("-created_at")
            .first()
        )
        if pending_payment is None:
            pending_payment = Payment.objects.create(
                order=order,
                provider=Payment.Provider.SEPAY,
                method=Payment.Method.BANK_TRANSFER_QR,
                status=Payment.Status.PENDING,
                amount=order.total_amount,
                transfer_content=order.order_code,
            )

    wallet = get_or_create_wallet(request.user)
    bank_name = getattr(settings, "SEPAY_BANK_NAME", None) or os.getenv("SEPAY_BANK_NAME", "MBBank")
    account_number = getattr(settings, "SEPAY_ACCOUNT_NUMBER", None) or os.getenv(
        "SEPAY_ACCOUNT_NUMBER", "0000000000"
    )
    account_name = getattr(settings, "SEPAY_ACCOUNT_NAME", None) or os.getenv(
        "SEPAY_ACCOUNT_NAME", "LEARNHUB DEMO"
    )
    qr_url = build_vietqr_url(order.total_amount, order.order_code)

    return render(
        request,
        "payments/order_payment.html",
        {
            "order": order,
            "payment": pending_payment,
            "wallet": wallet,
            "bank_name": bank_name,
            "account_number": account_number,
            "account_name": account_name,
            "qr_url": qr_url,
            "debug_mode": settings.DEBUG,
        },
    )


@login_required
def order_payment_status_view(request, order_code):
    """REQ-PAY-01: Lightweight JSON polling endpoint scoped strictly to request.user."""
    order = get_object_or_404(Order, order_code=order_code, user=request.user)
    expire_order_if_overdue(order)
    return JsonResponse(
        {
            "order_code": order.order_code,
            "status": order.status,
            "status_display": order.get_status_display(),
            "is_paid": order.status == Order.Status.PAID,
            "is_expired": order.status == Order.Status.EXPIRED,
            "paid_at": order.paid_at.isoformat() if order.paid_at else None,
        },
        status=200,
    )


@login_required
@require_POST
def pay_order_with_wallet_view(request, order_code):
    """REQ-PAY-06: Pay user's own order using Wallet balance."""
    order = get_object_or_404(Order, order_code=order_code, user=request.user)
    try:
        pay_order_with_wallet(request.user, order)
        messages.success(
            request,
            f"Đã thanh toán thành công đơn hàng {order.order_code} bằng Ví LearnHub.",
        )
    except ValidationError as exc:
        messages.error(request, _extract_error_message(exc))
    return redirect("orders:order_detail", order_code=order.order_code)


@login_required
def order_invoice_pdf_view(request, order_code):
    """
    REQ-PAY-08: Download invoice PDF for a PAID order.
    - Non-owner non-admin -> HTTP 403.
    - Non-paid order -> HTTP 400.
    """
    order = get_object_or_404(
        Order.objects.select_related("user", "voucher").prefetch_related("items"),
        order_code=order_code,
    )
    try:
        pdf_bytes = generate_invoice_pdf(order, request.user)
    except ValidationError as exc:
        return HttpResponse(_extract_error_message(exc), status=400, content_type="text/plain; charset=utf-8")

    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="invoice-{order.order_code}.pdf"'
    return response


@login_required
def admin_transactions_view(request):
    """REQ-PAY-09: Admin-only payment transaction history with status/method/date filters."""
    if not is_admin_user(request.user):
        raise PermissionDenied("Chỉ Quản trị viên mới được xem lịch sử giao dịch.")

    status = request.GET.get("status", "").strip()
    method = request.GET.get("method", "").strip()
    provider = request.GET.get("provider", "").strip()
    date_from = request.GET.get("date_from", "").strip()
    date_to = request.GET.get("date_to", "").strip()

    payments = filter_payments(
        status=status,
        method=method,
        provider=provider,
        date_from=date_from,
        date_to=date_to,
    )

    return render(
        request,
        "payments/admin_transactions.html",
        {
            "payments": payments,
            "status_choices": Payment.Status.choices,
            "selected_status": status,
            "selected_method": method,
            "selected_provider": provider,
            "date_from": date_from,
            "date_to": date_to,
            "export_querystring": request.GET.urlencode(),
        },
    )


@login_required
def admin_transactions_export_view(request):
    """REQ-PAY-09: Admin-only Excel (.xlsx) export matching the exact active filters."""
    if not is_admin_user(request.user):
        raise PermissionDenied("Chỉ Quản trị viên mới được xuất Excel lịch sử giao dịch.")

    payments = filter_payments(
        status=request.GET.get("status", ""),
        method=request.GET.get("method", ""),
        provider=request.GET.get("provider", ""),
        date_from=request.GET.get("date_from", ""),
        date_to=request.GET.get("date_to", ""),
    )
    xlsx_bytes = export_payments_to_xlsx(payments)
    response = HttpResponse(
        xlsx_bytes,
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = 'attachment; filename="learnhub-transactions.xlsx"'
    return response


@login_required
def admin_revenue_dashboard_view(request):
    """REQ-PAY-10: Admin-only Chart.js revenue dashboard (day/week/month, net of refunds)."""
    if not is_admin_user(request.user):
        raise PermissionDenied("Chỉ Quản trị viên mới được xem biểu đồ doanh thu.")

    period = request.GET.get("period", "day").strip().lower()
    if period not in {"day", "week", "month"}:
        period = "day"
    revenue_data = get_revenue_series(
        period=period,
        date_from=request.GET.get("date_from", ""),
        date_to=request.GET.get("date_to", ""),
    )
    return render(
        request,
        "payments/revenue_dashboard.html",
        {
            "selected_period": period,
            "revenue_data": revenue_data,
        },
    )


@login_required
def admin_revenue_data_view(request):
    """REQ-PAY-10: Admin-only JSON data endpoint for Chart.js."""
    if not is_admin_user(request.user):
        raise PermissionDenied("Chỉ Quản trị viên mới được truy cập dữ liệu doanh thu.")

    data = get_revenue_series(
        period=request.GET.get("period", "day"),
        date_from=request.GET.get("date_from", ""),
        date_to=request.GET.get("date_to", ""),
    )
    return JsonResponse(data, status=200)
