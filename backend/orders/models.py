from datetime import timedelta
from decimal import Decimal

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator, RegexValidator
from django.db import models
from django.db.models import F, Q
from django.utils import timezone
from django.utils.text import slugify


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
    course = models.ForeignKey(
        "courses.Course",
        on_delete=models.PROTECT,
        related_name="cart_items",
        verbose_name="khóa học",
    )
    added_at = models.DateTimeField("thêm lúc", auto_now_add=True)

    class Meta:
        verbose_name = "mục giỏ hàng"
        verbose_name_plural = "mục giỏ hàng"
        constraints = [
            models.UniqueConstraint(
                fields=["cart", "course"],
                name="uniq_cart_item_cart_course",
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
    assigned_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="assigned_vouchers",
        verbose_name="người dùng được cấp",
    )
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
    course = models.ForeignKey(
        "courses.Course",
        on_delete=models.PROTECT,
        related_name="order_items",
        verbose_name="khóa học",
    )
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
                fields=["order", "course"],
                name="uniq_order_item_order_course",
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


class Combo(models.Model):
    title = models.CharField("tên combo", max_length=255)
    slug = models.SlugField("slug", max_length=255, unique=True, blank=True)
    description = models.TextField("mô tả", blank=True)
    courses = models.ManyToManyField(
        "courses.Course",
        related_name="combos",
        verbose_name="khóa học trong combo",
    )
    combo_price = models.DecimalField(
        "giá combo (VND)",
        max_digits=12,
        decimal_places=0,
    )
    is_active = models.BooleanField("đang kích hoạt", default=True, db_index=True)
    valid_from = models.DateTimeField("hiệu lực từ", null=True, blank=True)
    valid_until = models.DateTimeField("hết hạn lúc", null=True, blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)
    updated_at = models.DateTimeField("cập nhật lúc", auto_now=True)

    class Meta:
        verbose_name = "combo khóa học"
        verbose_name_plural = "combo khóa học"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(combo_price__gte=0),
                name="chk_combo_price_non_negative",
            ),
            models.CheckConstraint(
                condition=(
                    Q(valid_from__isnull=True)
                    | Q(valid_until__isnull=True)
                    | Q(valid_until__gt=F("valid_from"))
                ),
                name="chk_combo_valid_window",
            ),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title.replace("đ", "d").replace("Đ", "D")) or "combo"
            candidate = base[:255]
            idx = 2
            while Combo.objects.exclude(pk=self.pk).filter(slug=candidate).exists():
                suffix = f"-{idx}"
                candidate = f"{base[:255 - len(suffix)]}{suffix}"
                idx += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def is_available(self, at=None):
        now = at or timezone.now()
        if not self.is_active:
            return False
        if self.valid_from and now < self.valid_from:
            return False
        if self.valid_until and now >= self.valid_until:
            return False
        return True

    def original_total_price(self):
        return sum((course.price for course in self.courses.all()), Decimal("0"))

    def savings_amount(self):
        diff = self.original_total_price() - self.combo_price
        return diff if diff > 0 else Decimal("0")

    def __str__(self):
        return self.title


class FlashSale(models.Model):
    course = models.ForeignKey(
        "courses.Course",
        on_delete=models.CASCADE,
        related_name="flash_sales",
        verbose_name="khóa học",
    )
    title = models.CharField("tên chương trình", max_length=255, blank=True)
    sale_price = models.DecimalField(
        "giá flash sale (VND)",
        max_digits=12,
        decimal_places=0,
    )
    starts_at = models.DateTimeField("bắt đầu lúc", db_index=True)
    ends_at = models.DateTimeField("kết thúc lúc", db_index=True)
    is_active = models.BooleanField("đang kích hoạt", default=True, db_index=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "flash sale"
        verbose_name_plural = "flash sale"
        ordering = ["ends_at", "sale_price"]
        constraints = [
            models.CheckConstraint(
                condition=Q(sale_price__gte=0),
                name="chk_flash_sale_price_non_negative",
            ),
            models.CheckConstraint(
                condition=Q(ends_at__gt=F("starts_at")),
                name="chk_flash_sale_valid_window",
            ),
        ]

    def is_running(self, at=None):
        now = at or timezone.now()
        return self.is_active and self.starts_at <= now < self.ends_at

    def __str__(self):
        label = self.title or f"FlashSale #{self.pk}"
        return f"{label} - {self.course.title} ({self.sale_price} VND)"


class ReferralCode(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="referral_code",
        verbose_name="chủ mã giới thiệu",
    )
    code = models.CharField(
        "mã giới thiệu",
        max_length=24,
        unique=True,
        validators=[alphanumeric_order_code_validator],
    )
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "mã giới thiệu"
        verbose_name_plural = "mã giới thiệu"

    def __str__(self):
        return f"{self.code} ({self.user.email})"


class Referral(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Chờ đơn đầu tiên"
        REWARDED = "rewarded", "Đã phát thưởng"
        REJECTED = "rejected", "Từ chối"

    referrer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="referrals_sent",
        verbose_name="người giới thiệu",
    )
    referee = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="referral_received",
        verbose_name="người được giới thiệu",
    )
    referral_code = models.ForeignKey(
        ReferralCode,
        on_delete=models.PROTECT,
        related_name="referrals",
        verbose_name="mã giới thiệu đã dùng",
    )
    status = models.CharField(
        "trạng thái",
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )
    first_order = models.OneToOneField(
        Order,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="referral_reward",
        verbose_name="đơn hàng đầu tiên",
    )
    referrer_voucher = models.ForeignKey(
        Voucher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="referrer_rewards",
        verbose_name="voucher người giới thiệu",
    )
    referee_voucher = models.ForeignKey(
        Voucher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="referee_rewards",
        verbose_name="voucher người được giới thiệu",
    )
    rewarded_at = models.DateTimeField("phát thưởng lúc", null=True, blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "lượt giới thiệu"
        verbose_name_plural = "lượt giới thiệu"
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(
                condition=~Q(referrer=F("referee")),
                name="chk_referral_no_self_referral",
            ),
        ]

    def __str__(self):
        return f"Referral<{self.referrer_id} -> {self.referee_id}> ({self.status})"


class GiftCode(models.Model):
    class Status(models.TextChoices):
        PENDING_PAYMENT = "pending_payment", "Chờ thanh toán"
        ACTIVE = "active", "Chờ kích hoạt"
        REDEEMED = "redeemed", "Đã kích hoạt"
        CANCELLED = "cancelled", "Đã hủy"

    code = models.CharField(
        "mã nhận quà",
        max_length=32,
        unique=True,
        validators=[alphanumeric_order_code_validator],
    )
    order = models.ForeignKey(
        Order,
        on_delete=models.PROTECT,
        related_name="gift_codes",
        verbose_name="đơn hàng tặng",
    )
    course = models.ForeignKey(
        "courses.Course",
        on_delete=models.PROTECT,
        related_name="gift_codes",
        verbose_name="khóa học tặng",
    )
    purchaser = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="gifts_sent",
        verbose_name="người tặng",
    )
    recipient_email = models.EmailField("email người nhận")
    recipient_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="gifts_redeemed",
        verbose_name="người kích hoạt",
    )
    status = models.CharField(
        "trạng thái",
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING_PAYMENT,
        db_index=True,
    )
    note = models.TextField("lời chúc", blank=True)
    email_sent_at = models.DateTimeField("gửi email lúc", null=True, blank=True)
    redeemed_at = models.DateTimeField("kích hoạt lúc", null=True, blank=True)
    created_at = models.DateTimeField("tạo lúc", auto_now_add=True)

    class Meta:
        verbose_name = "mã nhận quà"
        verbose_name_plural = "mã nhận quà"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.code} ({self.status})"
