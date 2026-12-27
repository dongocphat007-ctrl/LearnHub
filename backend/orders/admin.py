from django.contrib import admin

from .models import (
    Cart,
    CartItem,
    Combo,
    FlashSale,
    GiftCode,
    Order,
    OrderItem,
    Referral,
    ReferralCode,
    Voucher,
)


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "updated_at")
    search_fields = ("user__email",)
    inlines = [CartItemInline]


@admin.register(Voucher)
class VoucherAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "discount_percent",
        "max_discount_amount",
        "used_count",
        "usage_limit",
        "assigned_user",
        "is_active",
        "valid_from",
        "valid_until",
    )
    list_filter = ("is_active",)
    search_fields = ("code", "assigned_user__email")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = (
        "course",
        "course_title_snapshot",
        "original_price_snapshot",
        "unit_price_snapshot",
        "created_at",
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "order_code",
        "user",
        "status",
        "total_amount",
        "expires_at",
        "paid_at",
        "created_at",
    )
    list_filter = ("status",)
    search_fields = ("order_code", "user__email")
    inlines = [OrderItemInline]


@admin.register(Combo)
class ComboAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "combo_price", "is_active", "valid_from", "valid_until")
    list_filter = ("is_active",)
    search_fields = ("title", "slug")
    filter_horizontal = ("courses",)


@admin.register(FlashSale)
class FlashSaleAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "sale_price", "starts_at", "ends_at", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "course__title")


@admin.register(ReferralCode)
class ReferralCodeAdmin(admin.ModelAdmin):
    list_display = ("code", "user", "created_at")
    search_fields = ("code", "user__email")


@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = ("referrer", "referee", "referral_code", "status", "first_order", "rewarded_at")
    list_filter = ("status",)
    search_fields = ("referrer__email", "referee__email", "referral_code__code")


@admin.register(GiftCode)
class GiftCodeAdmin(admin.ModelAdmin):
    list_display = (
        "code",
        "course",
        "purchaser",
        "recipient_email",
        "recipient_user",
        "status",
        "email_sent_at",
        "redeemed_at",
    )
    list_filter = ("status",)
    search_fields = ("code", "recipient_email", "purchaser__email", "order__order_code")
