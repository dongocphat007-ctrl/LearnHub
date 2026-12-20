from django.contrib import messages
from django.shortcuts import redirect
from django.views.generic import CreateView, TemplateView
from .forms import RegisterForm


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "accounts/register.html"

    def form_valid(self, form):
        self.object = form.save()
        messages.success(self.request, "Tạo tài khoản học viên thành công.")
        return redirect("accounts:register_complete")


class RegistrationCompleteView(TemplateView):
    template_name = "accounts/register_complete.html"
