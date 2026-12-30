from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from orders.models import Order
from orders.services.cart_service import (
    add_course_to_cart,
    clear_cart,
    get_cart_summary,
    remove_course_from_cart,
)
from orders.services.order_service import (
    create_order_from_cart,
    expire_order_if_overdue,
    expire_overdue_orders,
)
from payments.services.webhook_service import build_vietqr_url


def _extract_error_message(exc: ValidationError) -> str:
    if hasattr(exc, "messages") and exc.messages:
        return " ".join(str(msg) for msg in exc.messages)
    return str(exc)


def _is_admin(user) -> bool:
    return bool(
        user
        and user.is_authenticated
        and user.is_active
        and (
            user.is_superuser
            or user.is_staff
            or getattr(user, "is_admin_role", False)
            or getattr(user, "role", "") == "admin"
        )
    )


def _safe_redirect(request, candidate: str | None, fallback: str = "orders:cart"):
    """Prevent Open Redirect by validating `next` against current host and scheme."""
    if candidate and url_has_allowed_host_and_scheme(
        url=candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(candidate)
    return redirect(fallback)


@login_required
def cart_view(request):
    if request.method == "POST":
        action = request.POST.get("action", "")
        if action == "checkout":
            try:
                order = create_order_from_cart(request.user)
                if order.status == Order.Status.PAID:
                    messages.success(
                        request,
                        f"Đơn hàng miễn phí {order.order_code} đã được xác nhận và kích hoạt khóa học.",
                    )
                    return redirect("orders:order_detail", order_code=order.order_code)
                messages.success(request, f"Đã tạo đơn hàng {order.order_code}.")
                return redirect("payments:order_payment", order_code=order.order_code)
            except ValidationError as exc:
                messages.error(request, _extract_error_message(exc))
                return redirect("orders:cart")

    summary = get_cart_summary(request.user)
    return render(
        request,
        "orders/cart.html",
        {
            "item_rows": summary["item_rows"],
            "total_amount": summary["total_amount"],
        },
    )


@login_required
@require_POST
def cart_add_view(request, course_id):
    """REQ-ORDER-01: Add a published, unowned course to request.user's cart."""
    wants_json = request.headers.get("Accept") == "application/json"
    try:
        item, created = add_course_to_cart(request.user, course_id)
    except ValidationError as exc:
        msg = _extract_error_message(exc)
        if wants_json:
            return JsonResponse({"success": False, "error": msg}, status=400)
        messages.error(request, msg)
        return _safe_redirect(request, request.POST.get("next"), "orders:cart")

    summary = get_cart_summary(request.user)
    msg = (
        f"Đã thêm '{item.course.title}' vào giỏ hàng."
        if created
        else f"Khóa học '{item.course.title}' đã có trong giỏ hàng."
    )
    if wants_json:
        return JsonResponse(
            {
                "success": True,
                "created": created,
                "message": msg,
                "item_count": summary["item_count"],
                "total_amount": int(summary["total_amount"]),
            },
            status=200,
        )

    messages.success(request, msg) if created else messages.info(request, msg)
    return _safe_redirect(request, request.POST.get("next"), "orders:cart")


@login_required
@require_POST
def cart_remove_view(request, course_id):
    """REQ-ORDER-01: Remove a course strictly from request.user's own cart."""
    removed = remove_course_from_cart(request.user, course_id)
    summary = get_cart_summary(request.user)
    if request.headers.get("Accept") == "application/json":
        return JsonResponse(
            {
                "success": True,
                "removed": removed,
                "item_count": summary["item_count"],
                "total_amount": int(summary["total_amount"]),
            },
            status=200,
        )
    if removed:
        messages.info(request, "Đã xóa khóa học khỏi giỏ hàng.")
    return _safe_redirect(request, request.POST.get("next"), "orders:cart")


@login_required
@require_POST
def cart_clear_view(request):
    """REQ-ORDER-01: Clear all items strictly from request.user's own cart."""
    clear_cart(request.user)
    messages.info(request, "Đã xóa toàn bộ giỏ hàng.")
    return redirect("orders:cart")


@login_required
def order_history_view(request):
    """REQ-ORDER-02: Show only request.user's orders, auto-expiring overdue pending orders."""
    expire_overdue_orders(user=request.user)
    orders = (
        Order.objects.filter(user=request.user)
        .prefetch_related("items", "payments")
        .order_by("-created_at")
    )
    return render(request, "orders/order_history.html", {"orders": orders})


@login_required
def order_detail_view(request, order_code):
    queryset = Order.objects.prefetch_related("items", "payments")
    if _is_admin(request.user):
        order = get_object_or_404(queryset, order_code=order_code)
    else:
        order = get_object_or_404(queryset, order_code=order_code, user=request.user)

    expire_order_if_overdue(order)
    qr_url = (
        build_vietqr_url(order.total_amount, order.order_code)
        if order.status == Order.Status.PENDING and order.total_amount > 0
        else None
    )
    return render(
        request,
        "orders/order_detail.html",
        {
            "order": order,
            "qr_url": qr_url,
        },
    )
