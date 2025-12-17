"""
USER API URLs - For regular user-facing endpoints
Routes for registration, login, profile, and password management.
"""

from django.urls import include, path
from .views import (
    RegisterUserView,
    LoginUserView,
    UserProfileView,
    UserChangePasswordView,
    UserResetPasswordView,
)

urlpatterns = [
    # Public endpoints - No authentication required
    path('register/', RegisterUserView.as_view(), name='user-register'),
    path('login/', LoginUserView.as_view(), name='user-login'),
    path('reset-password/', UserResetPasswordView.as_view(), name='user-reset-password'),
    
    # User profile endpoints - Requires authentication (token)
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('change-password/', UserChangePasswordView.as_view(), name='user-change-password'),
]
