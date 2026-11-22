
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from accounts.api_views import AdminUserViewSet

router = DefaultRouter()
router.register("", AdminUserViewSet, basename="admin-user")

urlpatterns = [
    path("", include(router.urls)),
]
