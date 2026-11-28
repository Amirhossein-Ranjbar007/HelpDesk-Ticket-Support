from django.urls import path
from .views import RegisterView, VerifyRegisterView, LoginView, VerifyLoginView


app_name = 'users'




url_patterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-register', VerifyRegisterView.as_view(), name='verify_register'),
    path('login/', LoginView.as_view(), name='login'),
    path('verify-login', VerifyLoginView.as_view(), name='verify_login'),
]


