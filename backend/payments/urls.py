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
    path("admin/transactions/", views.admin_transactions_view, name="admin_transactions"),
    path(
        "admin/transactions/export/",
        views.admin_transactions_export_view,
        name="admin_transactions_export",
    ),
    path("admin/revenue/", views.admin_revenue_dashboard_view, name="admin_revenue_dashboard"),
    path("admin/revenue/data/", views.admin_revenue_data_view, name="admin_revenue_data"),
    path("wallet/", views.wallet_view, name="wallet"),
    path("orders/<str:order_code>/", views.order_payment_view, name="order_payment"),
    path("orders/<str:order_code>/status/", views.order_payment_status_view, name="order_payment_status"),
    path("orders/<str:order_code>/invoice.pdf", views.order_invoice_pdf_view, name="order_invoice_pdf"),
    path(
        "orders/<str:order_code>/pay-wallet/",
        views.pay_order_with_wallet_view,
        name="pay_order_with_wallet",
    ),
]
