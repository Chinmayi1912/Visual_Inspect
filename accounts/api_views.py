
from django.contrib.auth.models import User
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from accounts.permissions import IsAdmin
from accounts.serializers import AdminUserSerializer


class AdminUserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.select_related(
        "profile"
    ).order_by("id")

    serializer_class = AdminUserSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    http_method_names = ["get", "post", "patch", "head", "options"]
