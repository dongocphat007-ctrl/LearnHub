"""Service thông báo dùng chung cho toàn bộ LearnHub (REQ-NOTI-01).

Contract bàn giao cho các module khác (`courses`, `orders`, `payments`, `learning`):
    create_notification(user, title, link="", *, message="", category="system", event_key=None)
"""

from __future__ import annotations

from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone

from .models import Notification


def _sanitize_link(link: str | None) -> str:
    if not isinstance(link, str):
        return ""
    cleaned = link.strip()
    if not cleaned:
        return ""
    if any(ch in cleaned for ch in ("\r", "\n", "\x00")):
        return ""
    if cleaned.startswith("/") and not cleaned.startswith("//"):
        return cleaned[:500]
    if cleaned.startswith("https://") or cleaned.startswith("http://"):
        return cleaned[:500]
    return ""


def create_notification(
    user,
    title: str,
    link: str = "",
    *,
    message: str = "",
    category: str = Notification.Category.SYSTEM,
    event_key: str | None = None,
) -> Notification:
    """Tạo thông báo cho `user` (hỗ trợ chống trùng qua `event_key`)."""
    if user is None or not getattr(user, "pk", None):
        raise ValueError("Người nhận thông báo phải là tài khoản hợp lệ đã lưu trong CSDL.")

    cleaned_title = (title or "").strip()
    if not cleaned_title:
        raise ValueError("Tiêu đề thông báo không được để trống.")

    valid_categories = set(Notification.Category.values)
    resolved_category = category if category in valid_categories else Notification.Category.SYSTEM
    cleaned_link = _sanitize_link(link)
    cleaned_message = (message or "").strip()
    cleaned_event_key = event_key.strip()[:120] if isinstance(event_key, str) and event_key.strip() else None

    if cleaned_event_key:
        try:
            with transaction.atomic():
                notification, _ = Notification.objects.get_or_create(
                    user=user,
                    event_key=cleaned_event_key,
                    defaults={
                        "title": cleaned_title[:255],
                        "message": cleaned_message,
                        "link": cleaned_link,
                        "category": resolved_category,
                    },
                )
                return notification
        except IntegrityError:
            return Notification.objects.get(user=user, event_key=cleaned_event_key)

    return Notification.objects.create(
        user=user,
        title=cleaned_title[:255],
        message=cleaned_message,
        link=cleaned_link,
        category=resolved_category,
    )


def get_user_notifications(user, *, unread_only: bool = False):
    qs = Notification.objects.filter(user=user)
    if unread_only:
        qs = qs.filter(is_read=False)
    return qs


def get_unread_count(user) -> int:
    if user is None or not getattr(user, "is_authenticated", False):
        return 0
    return Notification.objects.filter(user=user, is_read=False).count()


def mark_notification_as_read(user, notification_id: int) -> Notification:
    """Đánh dấu đã đọc một thông báo thuộc đúng `user`; trả 404 nếu không thuộc quyền sở hữu."""
    notification = get_object_or_404(Notification, pk=notification_id, user=user)
    if not notification.is_read:
        notification.is_read = True
        notification.read_at = timezone.now()
        notification.save(update_fields=["is_read", "read_at"])
    return notification


def mark_all_as_read(user) -> int:
    """Đánh dấu đã đọc toàn bộ thông báo chưa đọc của `user`."""
    return Notification.objects.filter(user=user, is_read=False).update(
        is_read=True,
        read_at=timezone.now(),
    )
