
from django.urls import path
from django.contrib.auth.views import LogoutView

from accounts.views import (
    VisualInspectLoginView,
    first_time_password_setup,
    admin_dashboard,
    engineer_dashboard,
    supervisor_dashboard,
)

urlpatterns = [
    path(
        'login/',
        VisualInspectLoginView.as_view(),
        name='login',
    ),

    path(
        'setup-password/',
        first_time_password_setup,
        name='setup-password',
    ),

    path(
        'logout/',
        LogoutView.as_view(next_page='login'),
        name='logout',
    ),

    path(
        'admin/dashboard/',
        admin_dashboard,
        name='admin-dashboard',
    ),

    path(
        'engineer/dashboard/',
        engineer_dashboard,
        name='engineer-dashboard',
    ),

    path(
        'supervisor/dashboard/',
        supervisor_dashboard,
        name='supervisor-dashboard',
    ),
]
