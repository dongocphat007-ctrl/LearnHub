from functools import wraps

from django.conf import settings
from django.contrib.auth import logout
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied


def role_required(*allowed_roles):
    """Enforce authentication, active account, and allowed role(s) at the backend."""
    normalized_roles = {str(role) for role in allowed_roles}

    def decorator(view_func):
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return redirect_to_login(
                    request.get_full_path(),
                    login_url=settings.LOGIN_URL,
                )
            if not request.user.is_active:
                logout(request)
                return redirect_to_login(
                    request.get_full_path(),
                    login_url=settings.LOGIN_URL,
                )
            if normalized_roles and request.user.role not in normalized_roles:
                raise PermissionDenied("Bạn không có quyền truy cập trang này.")
            return view_func(request, *args, **kwargs)

        return _wrapped

    return decorator


class RoleRequiredMixin:
    """Class-based view mixin matching role_required(*allowed_roles)."""

    allowed_roles: tuple[str, ...] = ()

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(
                request.get_full_path(),
                login_url=settings.LOGIN_URL,
            )
        if not request.user.is_active:
            logout(request)
            return redirect_to_login(
                request.get_full_path(),
                login_url=settings.LOGIN_URL,
            )
        normalized_roles = {str(role) for role in self.allowed_roles}
        if normalized_roles and request.user.role not in normalized_roles:
            raise PermissionDenied("Bạn không có quyền truy cập trang này.")
        return super().dispatch(request, *args, **kwargs)
