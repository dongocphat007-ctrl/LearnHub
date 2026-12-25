from django.contrib import admin

from .models import Cart, CartItem, Order, OrderItem, Voucher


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
        "is_active",
        "valid_from",
        "valid_until",
    )
    list_filter = ("is_active",)
    search_fields = ("code",)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = (
        "course_id",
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
