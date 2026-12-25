from django.contrib import admin

from .models import (
    Payment,
    PaymentReconciliationLog,
    Wallet,
    WalletTopUp,
    WalletTransaction,
)


class PaymentReconciliationLogInline(admin.TabularInline):
    model = PaymentReconciliationLog
    extra = 0
    readonly_fields = ("actor", "action", "previous_status", "new_status", "note", "created_at")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "order",
        "provider",
        "method",
        "status",
        "amount",
        "received_amount",
        "provider_transaction_id",
        "paid_at",
    )
    list_filter = ("provider", "method", "status")
    search_fields = ("order__order_code", "provider_transaction_id", "transfer_content")
    inlines = [PaymentReconciliationLogInline]


@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "balance", "updated_at")
    search_fields = ("user__email",)


@admin.register(WalletTopUp)
class WalletTopUpAdmin(admin.ModelAdmin):
    list_display = ("topup_code", "wallet", "amount", "status", "provider_transaction_id", "completed_at")
    list_filter = ("status",)
    search_fields = ("topup_code", "provider_transaction_id", "wallet__user__email")


@admin.register(WalletTransaction)
class WalletTransactionAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "wallet",
        "transaction_type",
        "amount",
        "balance_before",
        "balance_after",
        "reference_code",
        "created_at",
    )
    list_filter = ("transaction_type",)
    search_fields = ("reference_code", "idempotency_key", "wallet__user__email")
