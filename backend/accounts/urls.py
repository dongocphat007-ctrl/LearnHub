from django.urls import path

from . import views

app_name = "accounts"
urlpatterns = [
    path("register/", views.register_disabled_view, name="register"),
    path("register/complete/", views.register_disabled_view, name="register_complete"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path(
        "password-reset/",
        views.LearnHubPasswordResetView.as_view(),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        views.LearnHubPasswordResetDoneView.as_view(),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        views.LearnHubPasswordResetConfirmView.as_view(),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        views.LearnHubPasswordResetCompleteView.as_view(),
        name="password_reset_complete",
    ),
    path("google/login/", views.google_oauth_start, name="google_login"),
    path("google/callback/", views.google_oauth_callback, name="google_callback"),
    path("profile/", views.profile_view, name="profile"),
    path("admin/users/", views.admin_user_list_view, name="admin_user_list"),
    path("admin/users/create/", views.admin_user_create_view, name="admin_user_create"),
    path(
        "admin/users/<int:user_id>/update/",
        views.admin_user_update_view,
        name="admin_user_update",
    ),
    path(
        "admin/departments/create/",
        views.admin_department_create_view,
        name="admin_department_create",
    ),
    path(
        "admin/positions/create/",
        views.admin_position_create_view,
        name="admin_position_create",
    ),
]
