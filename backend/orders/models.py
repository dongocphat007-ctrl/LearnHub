from datetime import timedelta
from decimal import Decimal

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models
from django.db.models import F, Q
from django.utils import timezone


alphanumeric_order_code_validator = RegexValidator(
    regex=r"^[A-Za-z0-9]+$",
    message="Mã đơn hàng chỉ được gồm chữ và số (ví dụ: LH20261219001).",
)


def default_order_expires_at():
    return timezone.now() + timedelta(minutes=30)


class Cart(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="cart",
        verbose_name="người dùng",
    )
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "giỏ hàng"
        verbose_name_plural = "giỏ hàng"

    def __str__(self):
        return f"Cart<{self.user_id}>"


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="giỏ hàng",
    )
    # TODO(T2-dependency: Nhi/courses): chuyển sang ForeignKey("courses.Course", on_delete=models.PROTECT)
    # sau khi app `courses` được merge vào nhánh develop.
    course_id = models.BigIntegerField("ID khóa học", db_index=True)
    added_at = models.DateTimeField("thêm lúc", auto_now_add=True)

    class Meta:
        verbose_name = "mục giỏ hàng"
        verbose_name_plural = "mục giỏ hàng"
        constraints = [
            models.UniqueConstraint(
                fields=["cart", "course_id"],
                name="uniq_cart_item_cart_course",
            ),
            models.CheckConstraint(
                condition=Q(course_id__gt=0),
                name="chk_cart_item_course_id_positive",
            ),
        ]

    def __str__(self):
        return f"CartItem<cart={self.cart_id}, course={self.course_id}>"


class Voucher(models.Model):
    code = models.CharField("mã giảm giá", max_length=32, unique=True)
    discount_percent = models.PositiveSmallIntegerField(
        "phần trăm giảm",
        validators=[MinValueValidator(1), MaxValueValidator(100)],
    )
    max_discount_amount = models.DecimalField(
        "mức giảm tối đa (VND)",
        max_digits=12,
        decimal_places=0,
        default=Decimal("0"),
    )
    valid_from = models.DateTimeField("hiệu lực từ")
    valid_until = models.DateTimeField("hết hạn lúc")
    usage_limit = models.PositiveIntegerField("tổng lượt dùng")
    used_count = models.PositiveIntegerField("đã dùng", default=0)
    is_active = models.BooleanField("đang kích hoạt", default=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "mã giảm giá"
        verbose_name_plural = "mã giảm giá"
        constraints = [
            models.CheckConstraint(
                condition=Q(discount_percent__gte=1, discount_percent__lte=100),
                name="chk_voucher_discount_percent_range",
            ),
            models.CheckConstraint(
                condition=Q(max_discount_amount__gte=0),
                name="chk_voucher_max_discount_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(used_count__lte=F("usage_limit")),
                name="chk_voucher_used_lte_limit",
            ),
            models.CheckConstraint(
                condition=Q(valid_until__gt=F("valid_from")),
                name="chk_voucher_valid_window",
            ),
        ]

    def __str__(self):
        return self.code


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Chờ thanh toán"
        PAID = "paid", "Đã thanh toán"
        EXPIRED = "expired", "Hết hạn"
        CANCELLED = "cancelled", "Đã hủy"
        NEEDS_RECONCILIATION = "needs_reconciliation", "Cần đối soát"
        REFUNDED = "refunded", "Đã hoàn tiền"

    order_code = models.CharField(
        "mã đơn",
        max_length=20,
        unique=True,
        validators=[alphanumeric_order_code_validator],
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="orders",
        verbose_name="người mua",
    )
    voucher = models.ForeignKey(
        Voucher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="orders",
        verbose_name="mã giảm giá",
    )
    status = models.CharField(
        "trạng thái",
        max_length=24,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    subtotal_amount = models.DecimalField(
        "tạm tính (VND)",
        max_digits=12,
        decimal_places=0,
        default=Decimal("0"),
    )
    voucher_discount_amount = models.DecimalField(
        "giảm voucher (VND)",
        max_digits=12,
        decimal_places=0,
        default=Decimal("0"),
    )
    edu_discount_amount = models.DecimalField(
        "giảm học bổng .edu.vn (VND)",
        max_digits=12,
        decimal_places=0,
        default=Decimal("0"),
    )
    total_amount = models.DecimalField(
        "tổng thanh toán (VND)",
        max_digits=12,
        decimal_places=0,
        default=Decimal("0"),
    )
    expires_at = models.DateTimeField(
        "hết hạn thanh toán",
        default=default_order_expires_at,
    )
    paid_at = models.DateTimeField("thanh toán lúc", null=True, blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "đơn hàng"
        verbose_name_plural = "đơn hàng"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(subtotal_amount__gte=0),
                name="chk_order_subtotal_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(voucher_discount_amount__gte=0),
                name="chk_order_voucher_discount_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(edu_discount_amount__gte=0),
                name="chk_order_edu_discount_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(total_amount__gte=0),
                name="chk_order_total_non_negative",
            ),
        ]

    def __str__(self):
        return f"{self.order_code} ({self.status})"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="đơn hàng",
    )
    # TODO(T2-dependency: Nhi/courses): chuyển sang ForeignKey("courses.Course", on_delete=models.PROTECT)
    # sau khi app `courses` được merge vào nhánh develop.
    course_id = models.BigIntegerField("ID khóa học", db_index=True)
    course_title_snapshot = models.CharField("tên khóa học (snapshot)", max_length=255)
    original_price_snapshot = models.DecimalField(
        "giá gốc snapshot (VND)",
        max_digits=12,
        decimal_places=0,
    )
    unit_price_snapshot = models.DecimalField(
        "giá mua snapshot (VND)",
        max_digits=12,
        decimal_places=0,
    )
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "chi tiết đơn hàng"
        verbose_name_plural = "chi tiết đơn hàng"
        constraints = [
            models.UniqueConstraint(
                fields=["order", "course_id"],
                name="uniq_order_item_order_course",
            ),
            models.CheckConstraint(
                condition=Q(course_id__gt=0),
                name="chk_order_item_course_id_positive",
            ),
            models.CheckConstraint(
                condition=Q(original_price_snapshot__gte=0),
                name="chk_order_item_original_price_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(unit_price_snapshot__gte=0),
                name="chk_order_item_unit_price_non_negative",
            ),
        ]

    def __str__(self):
        return f"{self.order.order_code} - {self.course_title_snapshot}"
