"""
Admin API URLs - For administrator-only endpoints
All routes here require admin privileges (IsAdminUser permission)
"""

from django.urls import path
from .views import (
    AdminListUsersView,
    AdminUserDetailView,
    AdminDeleteUserView,
    AdminActivateUserView,
    AdminDeactivateUserView,
    AdminResetUserPasswordView,
)

urlpatterns = [
    # List all users
    path('users/', AdminListUsersView.as_view(), name='admin-list-users'),
    
    # View specific user details
    path('users/<int:user_id>/', AdminUserDetailView.as_view(), name='admin-user-detail'),
    
    # Delete user permanently
    path('users/<int:user_id>/delete/', AdminDeleteUserView.as_view(), name='admin-delete-user'),
    
    # Activate user (set is_active=True)
    path('users/<int:user_id>/activate/', AdminActivateUserView.as_view(), name='admin-activate-user'),
    
    # Deactivate user (set is_active=False)
    path('users/<int:user_id>/deactivate/', AdminDeactivateUserView.as_view(), name='admin-deactivate-user'),
    
    # Admin reset user password
    path('users/<int:user_id>/reset-password/', AdminResetUserPasswordView.as_view(), name='admin-reset-password'),
]
