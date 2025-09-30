"""URL declarations for account-related routes."""
from __future__ import annotations
from django.contrib.auth  import views as admin
from django.urls import path, include
from .views import (
    ProfileView,
    AccessibleLoginView,
    AccessibleLogoutView,
    PasswordChangeView,
    ProfileTemplateView,
    ProfileView,
    RegisterView,
    SignupView,
    LogoutView,
    hello_view,
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

app_name = "accounts"

urlpatterns = [
   
    path("admin/", admin.LoginView.as_view(), name="admin_login"),
    path("register/", RegisterView.as_view(), name="register"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("password-change/", PasswordChangeView.as_view(), name="password-change"),
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("signup/", SignupView.as_view(), name="signup"),
    path("login/", AccessibleLoginView.as_view(), name="login"),
    path("logout/", AccessibleLogoutView.as_view(), name="logout"),
    path("profile/",ProfileView.as_view(), name="profile"),
    path("profile/page/", ProfileTemplateView.as_view(), name="profile-page"),
    
    path("hello/",hello_view,name="hello"),
]
