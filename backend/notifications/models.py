from django.conf import settings
from django.db import models
from django.db.models import Q


class Notification(models.Model):
    """Thông báo trong hệ thống LearnHub (REQ-NOTI-01)."""

    class Category(models.TextChoices):
        SYSTEM = "system", "Hệ thống"
        PAYMENT = "payment", "Thanh toán"
        COURSE = "course", "Khóa học"
        COMMENT = "comment", "Bình luận"
        BADGE = "badge", "Huy hiệu"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
        verbose_name="người nhận",
    )
    title = models.CharField("tiêu đề", max_length=255)
    message = models.TextField("nội dung chi tiết", blank=True)
    link = models.CharField("đường dẫn liên kết", max_length=500, blank=True)
    category = models.CharField(
        "phân loại",
        max_length=32,
        choices=Category.choices,
        default=Category.SYSTEM,
        db_index=True,
    )
    event_key = models.CharField(
        "khóa chống trùng sự kiện",
        max_length=120,
        null=True,
        blank=True,
    )
    is_read = models.BooleanField("đã đọc", default=False, db_index=True)
    read_at = models.DateTimeField("đọc lúc", null=True, blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True, db_index=True)

    class Meta:
        verbose_name = "thông báo"
        verbose_name_plural = "thông báo"
        ordering = ["-created_at", "-id"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "event_key"],
                condition=Q(event_key__isnull=False),
                name="uniq_notification_user_event_key",
            ),
        ]

    def __str__(self):
        return f"Notification<{self.user_id}> {self.title[:50]}"
