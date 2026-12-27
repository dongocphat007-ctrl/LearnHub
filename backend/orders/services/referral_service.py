from datetime import timedelta
from decimal import Decimal
import secrets
from typing import Optional

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from orders.models import Order, Referral, ReferralCode, Voucher


DEFAULT_REFERRAL_REWARD_PERCENT = 15
DEFAULT_REFERRAL_REWARD_MAX_DISCOUNT = Decimal("150000")
DEFAULT_REFERRAL_REWARD_VALID_DAYS = 30
DEFAULT_REFERRAL_MAX_REWARDS_PER_USER = 20
DEFAULT_REFERRAL_MIN_ORDER_AMOUNT = Decimal("1")


class ReferralError(ValidationError):
    """Domain validation error for referral registration or reward rules."""


def _generate_unique_code(prefix: str, model_cls, field_name: str = "code", length: int = 8) -> str:
    alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    for _ in range(20):
        suffix = "".join(secrets.choice(alphabet) for _ in range(length))
        candidate = f"{prefix}{suffix}"
        if not model_cls.objects.filter(**{field_name: candidate}).exists():
            return candidate
    raise ReferralError("Không thể sinh mã duy nhất, vui lòng thử lại.")


def get_or_create_referral_code(user) -> ReferralCode:
    """REQ-ORDER-06: Every user has a unique personal referral code."""
    existing = ReferralCode.objects.filter(user=user).first()
    if existing is not None:
        return existing
    with transaction.atomic():
        existing = ReferralCode.objects.select_for_update().filter(user=user).first()
        if existing is not None:
            return existing
        code = _generate_unique_code("REF", ReferralCode)
        return ReferralCode.objects.create(user=user, code=code)


def register_referral(referee, code: str) -> Referral:
    """
    REQ-ORDER-06: Link a new user (`referee`) to a referrer's code.
    Blocks self-referral, repeated referrals, mutual/circular referrals,
    and users who already paid an order.
    """
    normalized = (code or "").strip().upper()
    if not normalized:
        raise ReferralError("Vui lòng nhập mã giới thiệu.")

    referral_code = ReferralCode.objects.select_related("user").filter(code__iexact=normalized).first()
    if referral_code is None:
        raise ReferralError("Mã giới thiệu không tồn tại.")

    referrer = referral_code.user
    if referrer.pk == referee.pk:
        raise ReferralError("Không thể tự sử dụng mã giới thiệu của chính mình.")

    with transaction.atomic():
        if Referral.objects.select_for_update().filter(referee=referee).exists():
            raise ReferralError("Tài khoản của bạn đã sử dụng mã giới thiệu trước đó.")

        if Referral.objects.filter(referrer=referee, referee=referrer).exists():
            raise ReferralError("Không thể giới thiệu chéo giữa hai tài khoản.")

        if Order.objects.filter(user=referee, status=Order.Status.PAID).exists():
            raise ReferralError("Chỉ tài khoản chưa phát sinh đơn hàng thanh toán mới được áp mã giới thiệu.")

        max_rewards = int(
            getattr(settings, "REFERRAL_MAX_REWARDS_PER_USER", DEFAULT_REFERRAL_MAX_REWARDS_PER_USER)
        )
        rewarded_count = Referral.objects.filter(
            referrer=referrer,
            status=Referral.Status.REWARDED,
        ).count()
        if rewarded_count >= max_rewards:
            raise ReferralError("Mã giới thiệu này đã đạt giới hạn nhận thưởng.")

        return Referral.objects.create(
            referrer=referrer,
            referee=referee,
            referral_code=referral_code,
            status=Referral.Status.PENDING,
        )


def _create_referral_reward_voucher(user, *, now) -> Voucher:
    percent = int(getattr(settings, "REFERRAL_REWARD_PERCENT", DEFAULT_REFERRAL_REWARD_PERCENT))
    max_discount = Decimal(
        str(getattr(settings, "REFERRAL_REWARD_MAX_DISCOUNT", DEFAULT_REFERRAL_REWARD_MAX_DISCOUNT))
    )
    valid_days = int(getattr(settings, "REFERRAL_REWARD_VALID_DAYS", DEFAULT_REFERRAL_REWARD_VALID_DAYS))
    code = _generate_unique_code("REFRW", Voucher)
    return Voucher.objects.create(
        code=code,
        discount_percent=percent,
        max_discount_amount=max_discount,
        valid_from=now,
        valid_until=now + timedelta(days=valid_days),
        usage_limit=1,
        used_count=0,
        is_active=True,
        assigned_user=user,
    )


def reward_referral_on_first_paid_order(order: Order) -> Optional[Referral]:
    """
    REQ-ORDER-06: When a referred user pays their first qualifying order, issue a
    single-use voucher to both referrer and referee. Strictly idempotent and atomic.
    """
    if order is None or order.status != Order.Status.PAID:
        return None

    min_amount = Decimal(
        str(getattr(settings, "REFERRAL_MIN_ORDER_AMOUNT", DEFAULT_REFERRAL_MIN_ORDER_AMOUNT))
    )
    if Decimal(order.total_amount) < min_amount:
        return None

    now = timezone.now()
    with transaction.atomic():
        referral = (
            Referral.objects.select_for_update()
            .select_related("referrer", "referee")
            .filter(referee_id=order.user_id)
            .first()
        )
        if referral is None or referral.status != Referral.Status.PENDING:
            return None

        if referral.referrer_id == referral.referee_id:
            referral.status = Referral.Status.REJECTED
            referral.save(update_fields=["status"])
            return None

        has_prior_paid_order = (
            Order.objects.filter(user_id=order.user_id, status=Order.Status.PAID)
            .exclude(pk=order.pk)
            .exists()
        )
        if has_prior_paid_order:
            referral.status = Referral.Status.REJECTED
            referral.save(update_fields=["status"])
            return None

        max_rewards = int(
            getattr(settings, "REFERRAL_MAX_REWARDS_PER_USER", DEFAULT_REFERRAL_MAX_REWARDS_PER_USER)
        )
        rewarded_count = Referral.objects.filter(
            referrer_id=referral.referrer_id,
            status=Referral.Status.REWARDED,
        ).count()
        if rewarded_count >= max_rewards:
            referral.status = Referral.Status.REJECTED
            referral.save(update_fields=["status"])
            return None

        referrer_voucher = _create_referral_reward_voucher(referral.referrer, now=now)
        referee_voucher = _create_referral_reward_voucher(referral.referee, now=now)

        referral.status = Referral.Status.REWARDED
        referral.first_order = order
        referral.referrer_voucher = referrer_voucher
        referral.referee_voucher = referee_voucher
        referral.rewarded_at = now
        referral.save(
            update_fields=[
                "status",
                "first_order",
                "referrer_voucher",
                "referee_voucher",
                "rewarded_at",
            ]
        )
        return referral
