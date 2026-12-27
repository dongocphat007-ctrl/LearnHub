from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ("email", "first_name", "last_name")
        labels = {"email": "Email", "first_name": "Tên", "last_name": "Họ"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        input_classes = "w-full px-3.5 py-2.5 rounded-md border border-border-subtle bg-surface text-main text-sm outline-none transition-fast focus:border-primary focus:ring-2 focus:ring-primary-glow placeholder:text-muted"
        for field in self.fields.values():
            field.widget.attrs["class"] = input_classes
        self.fields["password1"].label = "Mật khẩu"
        self.fields["password2"].label = "Nhập lại mật khẩu"

    def clean_email(self):
        email = User.objects.normalize_email(self.cleaned_data["email"]).lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email này đã được đăng ký.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = User.objects.normalize_email(user.email).lower()
        user.role = User.Role.STAFF
        if commit:
            user.save()
        return user
