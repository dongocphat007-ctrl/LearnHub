from .services import get_unread_count


def unread_notifications_count(request) -> dict[str, int]:
    """Đưa số thông báo chưa đọc vào context template cho biểu tượng chuông (REQ-NOTI-01)."""
    user = getattr(request, "user", None)
    return {"unread_notifications_count": get_unread_count(user)}
