from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email", "first_name", "last_name")
        labels = {"email": "Email", "first_name": "Tên", "last_name": "Họ"}

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = User.objects.normalize_email(user.email).lower()
        user.role = User.Role.STUDENT
        if commit:
            user.save()
        return user
