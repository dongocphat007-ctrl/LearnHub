from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from courses.models import Course
from orders.models import Combo, FlashSale, GiftCode, Order, Voucher
from orders.services.cart_service import (
    add_course_to_cart,
    clear_cart,
    get_cart_summary,
    remove_course_from_cart,
)
from orders.services.gift_service import create_gift_order, redeem_gift_code
from orders.services.order_service import (
    create_combo_order,
    create_order_from_cart,
    expire_order_if_overdue,
    expire_overdue_orders,
)
from orders.services.pricing_service import get_effective_price_info
from orders.services.referral_service import (
    get_or_create_referral_code,
    register_referral,
)
from orders.services.voucher_service import validate_voucher
from payments.services.reconciliation_service import is_admin_user
from payments.services.wallet_service import build_vietqr_url, get_or_create_wallet


def _extract_error_message(exc: ValidationError) -> str:
    if hasattr(exc, "messages") and exc.messages:
        return " ".join(str(msg) for msg in exc.messages)
    return str(exc)


@login_required
def cart_view(request):
    session_voucher_code = request.session.get("applied_voucher_code", "")

    if request.method == "POST":
        action = request.POST.get("action", "")
        if action == "apply_voucher":
            code = request.POST.get("voucher_code", "").strip()
            try:
                voucher = validate_voucher(code, user=request.user)
                request.session["applied_voucher_code"] = voucher.code
                messages.success(request, f"Đã áp dụng mã giảm giá {voucher.code}.")
            except ValidationError as exc:
                request.session.pop("applied_voucher_code", None)
                messages.error(request, _extract_error_message(exc))
            return redirect("orders:cart")

        if action == "remove_voucher":
            request.session.pop("applied_voucher_code", None)
            messages.info(request, "Đã gỡ mã giảm giá khỏi giỏ hàng.")
            return redirect("orders:cart")

        if action == "checkout":
            voucher_code = request.POST.get("voucher_code", "").strip() or session_voucher_code
            try:
                order = create_order_from_cart(
                    request.user,
                    voucher_code=voucher_code or None,
                )
                request.session.pop("applied_voucher_code", None)
                messages.success(request, f"Đã tạo đơn hàng {order.order_code}.")
                return redirect("payments:order_payment", order_code=order.order_code)
            except ValidationError as exc:
                messages.error(request, _extract_error_message(exc))
                return redirect("orders:cart")

    active_voucher = None
    if session_voucher_code:
        try:
            active_voucher = validate_voucher(session_voucher_code, user=request.user)
        except ValidationError:
            request.session.pop("applied_voucher_code", None)
            session_voucher_code = ""

    summary = get_cart_summary(request.user, voucher=active_voucher)

    return render(
        request,
        "orders/cart.html",
        {
            "item_rows": summary["item_rows"],
            "pricing": summary["pricing"],
            "applied_voucher_code": session_voucher_code,
        },
    )


@login_required
@require_POST
def cart_add_view(request, course_id):
    """REQ-ORDER-01: Add a published, unowned course to the authenticated user's cart."""
    wants_json = request.headers.get("Accept") == "application/json"
    try:
        item, created = add_course_to_cart(request.user, course_id)
    except ValidationError as exc:
        msg = _extract_error_message(exc)
        if wants_json:
            return JsonResponse({"success": False, "error": msg}, status=400)
        messages.error(request, msg)
        return redirect(request.POST.get("next") or "orders:cart")

    summary = get_cart_summary(request.user)
    if created:
        msg = f"Đã thêm '{item.course.title}' vào giỏ hàng."
    else:
        msg = f"Khóa học '{item.course.title}' đã có trong giỏ hàng."

    if wants_json:
        return JsonResponse(
            {
                "success": True,
                "created": created,
                "message": msg,
                "item_count": summary["item_count"],
                "total_amount": int(summary["pricing"].total_amount),
            },
            status=200,
        )

    messages.success(request, msg) if created else messages.info(request, msg)
    return redirect(request.POST.get("next") or "orders:cart")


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
                "total_amount": int(summary["pricing"].total_amount),
            },
            status=200,
        )
    if removed:
        messages.info(request, "Đã xóa khóa học khỏi giỏ hàng.")
    return redirect(request.POST.get("next") or "orders:cart")


@login_required
@require_POST
def cart_clear_view(request):
    """REQ-ORDER-01: Clear all items strictly from request.user's own cart."""
    clear_cart(request.user)
    request.session.pop("applied_voucher_code", None)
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
    return render(
        request,
        "orders/order_history.html",
        {"orders": orders},
    )


def promotions_view(request):
    now = timezone.now()
    combos = [
        combo
        for combo in Combo.objects.filter(is_active=True).prefetch_related("courses")
        if combo.is_available(at=now)
    ]
    flash_sales = list(
        FlashSale.objects.filter(
            is_active=True,
            starts_at__lte=now,
            ends_at__gt=now,
            course__status=Course.Status.PUBLISHED,
        )
        .select_related("course")
        .order_by("ends_at", "sale_price")
    )
    flash_sale_rows = [
        {
            "flash_sale": sale,
            "course": sale.course,
            "price_info": get_effective_price_info(sale.course, at=now),
        }
        for sale in flash_sales
    ]
    return render(
        request,
        "orders/promotions.html",
        {
            "combos": combos,
            "flash_sale_rows": flash_sale_rows,
        },
    )


@login_required
@require_POST
def buy_combo_view(request, slug):
    combo = get_object_or_404(Combo.objects.prefetch_related("courses"), slug=slug)
    voucher_code = request.POST.get("voucher_code", "").strip() or None
    try:
        order = create_combo_order(request.user, combo, voucher_code=voucher_code)
        messages.success(request, f"Đã tạo đơn mua combo '{combo.title}' ({order.order_code}).")
        return redirect("payments:order_payment", order_code=order.order_code)
    except ValidationError as exc:
        messages.error(request, _extract_error_message(exc))
        return redirect("orders:promotions")


@login_required
def referral_view(request):
    my_code = get_or_create_referral_code(request.user)
    if request.method == "POST":
        code = request.POST.get("referral_code", "").strip()
        try:
            register_referral(request.user, code)
            messages.success(
                request,
                "Đã áp dụng mã giới thiệu thành công! Khi bạn hoàn tất thanh toán đơn đầu tiên, cả hai sẽ nhận voucher.",
            )
            return redirect("orders:referral")
        except ValidationError as exc:
            messages.error(request, _extract_error_message(exc))

    referrals_sent = request.user.referrals_sent.select_related(
        "referee", "referrer_voucher", "first_order"
    )
    referral_received = getattr(request.user, "referral_received", None)
    my_vouchers = Voucher.objects.filter(assigned_user=request.user).order_by("-created_at")

    return render(
        request,
        "orders/referral.html",
        {
            "my_code": my_code,
            "referrals_sent": referrals_sent,
            "referral_received": referral_received,
            "my_vouchers": my_vouchers,
        },
    )


@login_required
def order_detail_view(request, order_code):
    queryset = Order.objects.prefetch_related("items", "payments")
    if is_admin_user(request.user):
        order = get_object_or_404(queryset, order_code=order_code)
    else:
        order = get_object_or_404(queryset, order_code=order_code, user=request.user)

    expire_order_if_overdue(order)
    wallet = get_or_create_wallet(request.user)
    qr_url = build_vietqr_url(order.total_amount, order.order_code)
    return render(
        request,
        "orders/order_detail.html",
        {
            "order": order,
            "wallet": wallet,
            "qr_url": qr_url,
            "debug_mode": settings.DEBUG,
        },
    )


@login_required
def gift_purchase_view(request):
    """REQ-ORDER-07: Buy a published course as a gift for a friend's email."""
    published_courses = Course.objects.filter(status=Course.Status.PUBLISHED).order_by("title")

    if request.method == "POST":
        course_id = request.POST.get("course_id", "").strip()
        recipient_email = request.POST.get("recipient_email", "").strip()
        note = request.POST.get("note", "").strip()
        course = Course.objects.filter(pk=course_id, status=Course.Status.PUBLISHED).first() if course_id.isdigit() else None
        try:
            order, gift = create_gift_order(
                request.user,
                course,
                recipient_email,
                note=note,
            )
            messages.success(
                request,
                f"Đã tạo đơn tặng khóa học {order.order_code}. Vui lòng thanh toán để kích hoạt mã quà.",
            )
            return redirect("payments:order_payment", order_code=order.order_code)
        except ValidationError as exc:
            messages.error(request, _extract_error_message(exc))

    gifts_sent = (
        GiftCode.objects.filter(purchaser=request.user)
        .select_related("course", "order", "recipient_user")
        .order_by("-created_at")
    )
    return render(
        request,
        "orders/gift_purchase.html",
        {
            "courses": published_courses,
            "gifts_sent": gifts_sent,
        },
    )


@login_required
def gift_redeem_view(request):
    """REQ-ORDER-07: Authenticated recipient redeems a one-time GiftCode to get Enrollment."""
    if request.method == "POST":
        code = request.POST.get("gift_code", "").strip()
        try:
            gift = redeem_gift_code(request.user, code)
            messages.success(
                request,
                f"Kích hoạt thành công! Bạn đã nhận được khóa học '{gift.course.title}'.",
            )
            return redirect("orders:gift_redeem")
        except ValidationError as exc:
            messages.error(request, _extract_error_message(exc))

    gifts_redeemed = (
        GiftCode.objects.filter(recipient_user=request.user)
        .select_related("course", "purchaser")
        .order_by("-redeemed_at")
    )
    return render(
        request,
        "orders/gift_redeem.html",
        {"gifts_redeemed": gifts_redeemed},
    )
