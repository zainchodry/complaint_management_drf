from django.urls import path
from . views import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('register/', RegisterView.as_view(), name = 'register'),
    path('login', TokenObtainPairView.as_view(), name = 'login'),
    path('logout', LogoutView.as_view(), name = 'logout'),
    path('password-change', PasswordChangeView.as_view(), name = 'password-change'),
    path('profile', ProfileView.as_view(), name = 'profile')
    
]
