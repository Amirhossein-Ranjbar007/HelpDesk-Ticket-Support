from django.urls import path
from .views import (RegisterView, VerifyRegisterView, LoginView, VerifyLoginView,
    ForgotPasswordView, VerifyForgotPasswordView, ResetPasswordView, LogoutView,
    ProfileView,ProfileUpdateView)


app_name = 'users'




urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-register', VerifyRegisterView.as_view(), name='verify_register'),
    path('login/', LoginView.as_view(), name='login'),
    path('verify-login/', VerifyLoginView.as_view(), name='verify_login'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot_password'),
    path('verify-new-password/', VerifyForgotPasswordView.as_view(), name='verify_new_password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('update-profile/', ProfileUpdateView.as_view(), name='update_profile'),
]


