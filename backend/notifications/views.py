from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .services import (
    get_unread_count,
    get_user_notifications,
    mark_all_as_read,
    mark_notification_as_read,
)


@login_required
def notification_list_view(request):
    filter_mode = request.GET.get("filter", "all").strip().lower()
    unread_only = filter_mode == "unread"
    notifications = get_user_notifications(request.user, unread_only=unread_only)
    return render(
        request,
        "notifications/list.html",
        {
            "notifications": notifications,
            "unread_count": get_unread_count(request.user),
            "filter_mode": "unread" if unread_only else "all",
        },
    )


@login_required
@require_POST
def notification_mark_read_view(request, notification_id: int):
    notification = mark_notification_as_read(request.user, notification_id)
    target = notification.link
    if target and url_has_allowed_host_and_scheme(
        url=target,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return redirect(target)
    return redirect("notifications:list")


@login_required
@require_POST
def notification_mark_all_read_view(request):
    updated = mark_all_as_read(request.user)
    if updated:
        messages.success(request, f"Đã đánh dấu đã đọc {updated} thông báo.")
    else:
        messages.info(request, "Không có thông báo chưa đọc nào.")
    return redirect("notifications:list")
