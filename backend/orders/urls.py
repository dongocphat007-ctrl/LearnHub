from django.urls import path

from orders import views

app_name = "orders"

urlpatterns = [
    path("cart/", views.cart_view, name="cart"),
    path("cart/add/<int:course_id>/", views.cart_add_view, name="cart_add"),
    path("cart/remove/<int:course_id>/", views.cart_remove_view, name="cart_remove"),
    path("cart/clear/", views.cart_clear_view, name="cart_clear"),
    path("history/", views.order_history_view, name="order_history"),
    path("<str:order_code>/", views.order_detail_view, name="order_detail"),
]
