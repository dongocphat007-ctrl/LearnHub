from decimal import Decimal

from django.conf import settings
from django.db import models
from django.db.models import Q


class Payment(models.Model):
    class Provider(models.TextChoices):
        SEPAY = "sepay", "SePay"
        WALLET = "wallet", "Ví LearnHub"
        MANUAL = "manual", "Thủ công (Admin)"

    class Method(models.TextChoices):
        BANK_TRANSFER_QR = "bank_transfer_qr", "Chuyển khoản QR"
        WALLET = "wallet", "Số dư ví"

    class Status(models.TextChoices):
        PENDING = "pending", "Chờ thanh toán"
        SUCCEEDED = "succeeded", "Thành công"
        FAILED = "failed", "Thất bại"
        NEEDS_RECONCILIATION = "needs_reconciliation", "Cần đối soát"
        REFUNDED = "refunded", "Đã hoàn tiền"

    order = models.ForeignKey(
        "orders.Order",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="payments",
        verbose_name="đơn hàng",
    )
    provider = models.CharField(
        "cổng thanh toán",
        max_length=24,
        choices=Provider.choices,
        default=Provider.SEPAY,
        db_index=True,
    )
    method = models.CharField(
        "phương thức",
        max_length=24,
        choices=Method.choices,
        default=Method.BANK_TRANSFER_QR,
        db_index=True,
    )
    status = models.CharField(
        "trạng thái",
        max_length=24,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    amount = models.DecimalField("số tiền cần thu (VND)", max_digits=12, decimal_places=0)
    received_amount = models.DecimalField(
        "số tiền thực nhận (VND)",
        max_digits=12,
        decimal_places=0,
        null=True,
        blank=True,
    )
    transfer_content = models.CharField("nội dung chuyển khoản", max_length=64, blank=True)
    provider_transaction_id = models.CharField(
        "mã giao dịch cổng",
        max_length=128,
        unique=True,
        null=True,
        blank=True,
    )
    raw_response = models.JSONField("dữ liệu đối soát gốc", default=dict, blank=True)
    paid_at = models.DateTimeField("thanh toán lúc", null=True, blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "giao dịch thanh toán"
        verbose_name_plural = "giao dịch thanh toán"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(amount__gte=0),
                name="chk_payment_amount_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(received_amount__isnull=True) | Q(received_amount__gte=0),
                name="chk_payment_received_amount_non_negative",
            ),
        ]

    def __str__(self):
        order_label = self.order.order_code if self.order_id else "UNMATCHED"
        return f"Payment<{self.pk}> {order_label} ({self.status})"


class PaymentReconciliationLog(models.Model):
    class Action(models.TextChoices):
        FLAGGED = "flagged", "Đánh dấu cần đối soát"
        APPROVED = "approved", "Xác nhận thủ công"
        REJECTED = "rejected", "Từ chối thủ công"

    payment = models.ForeignKey(
        Payment,
        on_delete=models.CASCADE,
        related_name="reconciliation_logs",
        verbose_name="giao dịch",
    )
    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="reconciliation_logs",
        verbose_name="người thực hiện",
    )
    action = models.CharField("hành động", max_length=24, choices=Action.choices)
    previous_status = models.CharField("trạng thái trước", max_length=24)
    new_status = models.CharField("trạng thái sau", max_length=24)
    note = models.TextField("ghi chú đối soát", blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "nhật ký đối soát"
        verbose_name_plural = "nhật ký đối soát"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Reconciliation<{self.payment_id}> {self.action}"


class Wallet(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="wallet",
        verbose_name="chủ ví",
    )
    balance = models.DecimalField(
        "số dư (VND)",
        max_digits=12,
        decimal_places=0,
        default=Decimal("0"),
    )
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "ví LearnHub"
        verbose_name_plural = "ví LearnHub"
        constraints = [
            models.CheckConstraint(
                condition=Q(balance__gte=0),
                name="chk_wallet_balance_non_negative",
            ),
        ]

    def __str__(self):
        return f"Wallet<{self.user_id}> balance={self.balance}"


class WalletTopUp(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Chờ nạp"
        SUCCEEDED = "succeeded", "Thành công"
        FAILED = "failed", "Thất bại"
        NEEDS_RECONCILIATION = "needs_reconciliation", "Cần đối soát"

    wallet = models.ForeignKey(
        Wallet,
        on_delete=models.PROTECT,
        related_name="topups",
        verbose_name="ví",
    )
    topup_code = models.CharField("mã nạp ví", max_length=32, unique=True)
    amount = models.DecimalField("số tiền nạp (VND)", max_digits=12, decimal_places=0)
    status = models.CharField(
        "trạng thái",
        max_length=24,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    provider_transaction_id = models.CharField(
        "mã giao dịch cổng",
        max_length=128,
        unique=True,
        null=True,
        blank=True,
    )
    raw_response = models.JSONField("dữ liệu đối soát gốc", default=dict, blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    completed_at = models.DateTimeField("hoàn tất lúc", null=True, blank=True)

    class Meta:
        verbose_name = "lệnh nạp ví"
        verbose_name_plural = "lệnh nạp ví"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(amount__gt=0),
                name="chk_wallet_topup_amount_positive",
            ),
        ]

    def __str__(self):
        return f"{self.topup_code} ({self.status})"


class WalletTransaction(models.Model):
    class TransactionType(models.TextChoices):
        TOPUP = "topup", "Nạp tiền"
        PAYMENT = "payment", "Thanh toán đơn hàng"
        REFUND = "refund", "Hoàn tiền"

    wallet = models.ForeignKey(
        Wallet,
        on_delete=models.PROTECT,
        related_name="transactions",
        verbose_name="ví",
    )
    transaction_type = models.CharField(
        "loại giao dịch",
        max_length=20,
        choices=TransactionType.choices,
        db_index=True,
    )
    amount = models.DecimalField("số tiền biến động (VND)", max_digits=12, decimal_places=0)
    balance_before = models.DecimalField("số dư trước (VND)", max_digits=12, decimal_places=0)
    balance_after = models.DecimalField("số dư sau (VND)", max_digits=12, decimal_places=0)
    reference_code = models.CharField("mã tham chiếu", max_length=64, blank=True)
    order = models.ForeignKey(
        "orders.Order",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="wallet_transactions",
        verbose_name="đơn hàng liên quan",
    )
    payment = models.ForeignKey(
        Payment,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="wallet_transactions",
        verbose_name="giao dịch liên quan",
    )
    idempotency_key = models.CharField("khóa chống trùng", max_length=128, unique=True)
    note = models.TextField("ghi chú", blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "biến động ví"
        verbose_name_plural = "biến động ví"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(amount__gt=0),
                name="chk_wallet_tx_amount_positive",
            ),
            models.CheckConstraint(
                condition=Q(balance_before__gte=0),
                name="chk_wallet_tx_balance_before_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(balance_after__gte=0),
                name="chk_wallet_tx_balance_after_non_negative",
            ),
        ]

    def __str__(self):
        return f"WalletTx<{self.transaction_type}> {self.amount} ({self.idempotency_key})"
