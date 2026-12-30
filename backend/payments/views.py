import json
import os

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import transaction
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from orders.models import Order
from orders.services.order_service import expire_order_if_overdue
from payments.models import Payment
from payments.services.webhook_service import (
    build_vietqr_url,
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
    """REQ-PAY-02: Real SePay webhook endpoint secured by Authorization: Apikey <key>."""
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
        {"success": True, "status": result.get("status", "processed")},
        status=200,
    )


@login_required
def order_payment_view(request, order_code):
    """REQ-PAY-01: Dedicated VietQR payment page strictly scoped to request.user."""
    with transaction.atomic():
        order = get_object_or_404(
            Order.objects.select_for_update(),
            order_code=order_code,
            user=request.user,
        )
        expire_order_if_overdue(order)

        pending_payment = None
        if order.status == Order.Status.PENDING and order.total_amount > 0:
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

    order_items = list(order.items.all())
    bank_name = getattr(settings, "SEPAY_BANK_NAME", None) or os.getenv("SEPAY_BANK_NAME", "MBBank")
    account_number = getattr(settings, "SEPAY_ACCOUNT_NUMBER", None) or os.getenv(
        "SEPAY_ACCOUNT_NUMBER", "0000000000"
    )
    account_name = getattr(settings, "SEPAY_ACCOUNT_NAME", None) or os.getenv(
        "SEPAY_ACCOUNT_NAME", "LEARNHUB DEMO"
    )
    qr_url = (
        build_vietqr_url(order.total_amount, order.order_code)
        if order.status == Order.Status.PENDING and order.total_amount > 0
        else None
    )

    return render(
        request,
        "payments/order_payment.html",
        {
            "order": order,
            "order_items": order_items,
            "payment": pending_payment,
            "bank_name": bank_name,
            "account_number": account_number,
            "account_name": account_name,
            "qr_url": qr_url,
        },
    )


@login_required
def order_payment_status_view(request, order_code):
    """REQ-PAY-01: Lightweight JSON polling endpoint strictly scoped to request.user."""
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
