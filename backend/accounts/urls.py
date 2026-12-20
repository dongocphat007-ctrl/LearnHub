from django.urls import path
from .views import RegisterView, RegistrationCompleteView

app_name = "accounts"
urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("register/complete/", RegistrationCompleteView.as_view(), name="register_complete"),
]
