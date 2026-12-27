from django.apps import AppConfig


def _handle_order_paid(sender, order=None, payment=None, **kwargs):
    if order is not None:
        from orders.services.gift_service import activate_gift_codes_for_order
        from orders.services.referral_service import reward_referral_on_first_paid_order

        reward_referral_on_first_paid_order(order)
        activate_gift_codes_for_order(order)


class OrdersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "orders"
    verbose_name = "Đơn hàng & Giỏ hàng"

    def ready(self):
        from payments.signals import order_paid

        order_paid.connect(
            _handle_order_paid,
            dispatch_uid="orders.reward_referral_on_first_paid_order",
            weak=False,
        )
