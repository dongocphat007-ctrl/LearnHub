from django.conf import settings
from django.db import models


class AIUsageRecord(models.Model):
    """Theo dõi hạn mức lượt gọi AI mỗi ngày theo từng người dùng (REQ-AI-01)."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ai_usage_records",
        verbose_name="người dùng",
    )
    usage_date = models.DateField("ngày sử dụng", db_index=True)
    request_count = models.PositiveIntegerField("số lượt gọi", default=0)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "lượt sử dụng AI theo ngày"
        verbose_name_plural = "lượt sử dụng AI theo ngày"
        ordering = ["-usage_date", "user_id"]
        constraints = [
            models.UniqueConstraint(
                fields=["user", "usage_date"],
                name="uniq_ai_usage_user_date",
            ),
        ]

    def __str__(self):
        return f"AIUsage<{self.user_id} {self.usage_date}: {self.request_count}>"


class AICacheEntry(models.Model):
    """Lưu cache phản hồi AI hợp lệ trong CSDL để tái sử dụng không tốn lượt gọi (REQ-AI-01)."""

    cache_key = models.CharField("khóa cache", max_length=64, unique=True)
    provider = models.CharField("nhà cung cấp", max_length=32, default="fallback")
    response_text = models.TextField("nội dung phản hồi")
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "cache phản hồi AI"
        verbose_name_plural = "cache phản hồi AI"
        ordering = ["-updated_at"]

    def __str__(self):
        return f"AICache<{self.provider}:{self.cache_key[:12]}>"
