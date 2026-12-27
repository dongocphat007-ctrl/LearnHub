from django.urls import path

from payments import views

app_name = "payments"

urlpatterns = [
    path("webhooks/sepay/", views.sepay_webhook_view, name="sepay_webhook"),
    path("orders/<str:order_code>/", views.order_payment_view, name="order_payment"),
    path("orders/<str:order_code>/status/", views.order_payment_status_view, name="order_payment_status"),
]
