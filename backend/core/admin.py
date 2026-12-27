from django.contrib import admin

from .models import AICacheEntry, AIUsageRecord


@admin.register(AIUsageRecord)
class AIUsageRecordAdmin(admin.ModelAdmin):
    list_display = ("user", "usage_date", "request_count", "updated_at")
    list_filter = ("usage_date",)
    search_fields = ("user__email",)
    readonly_fields = ("updated_at",)


@admin.register(AICacheEntry)
class AICacheEntryAdmin(admin.ModelAdmin):
    list_display = ("cache_key", "provider", "updated_at")
    list_filter = ("provider",)
    search_fields = ("cache_key",)
    readonly_fields = ("created_at", "updated_at")
