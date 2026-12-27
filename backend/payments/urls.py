from django.urls import path

from payments import views

app_name = "payments"

urlpatterns = [
    path("webhooks/sepay/", views.sepay_webhook_view, name="sepay_webhook"),
    path("webhooks/sepay/simulate/", views.simulate_sepay_webhook_view, name="simulate_sepay_webhook"),
    path("reconciliation/", views.reconciliation_list_view, name="reconciliation_list"),
    path(
        "reconciliation/<int:payment_id>/action/",
        views.reconciliation_action_view,
        name="reconciliation_action",
    ),
    path("wallet/", views.wallet_view, name="wallet"),
    path("orders/<str:order_code>/", views.order_payment_view, name="order_payment"),
    path("orders/<str:order_code>/status/", views.order_payment_status_view, name="order_payment_status"),
    path(
        "orders/<str:order_code>/pay-wallet/",
        views.pay_order_with_wallet_view,
        name="pay_order_with_wallet",
    ),
]
