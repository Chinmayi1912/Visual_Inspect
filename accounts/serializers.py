
from django.contrib.auth.models import User
from django.db import transaction
from rest_framework import serializers

from accounts.models import UserProfile


class AdminUserSerializer(serializers.ModelSerializer):
    role = serializers.ChoiceField(
        choices=UserProfile.ROLE_CHOICES,
        source="profile.role"
    )

    password = serializers.CharField(
        write_only=True,
        required=True,
        min_length=8
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "role",
            "is_active",
            "password",
        ]
        read_only_fields = ["id"]

    @transaction.atomic
    def create(self, validated_data):
        profile_data = validated_data.pop("profile")
        password = validated_data.pop("password")

        user = User(**validated_data)
        user.set_password(password)
        user.save()

        UserProfile.objects.create(
            user=user,
            role=profile_data["role"],
            password_setup_done=True
        )

        return user

    @transaction.atomic
    def update(self, instance, validated_data):
        profile_data = validated_data.pop("profile", {})
        validated_data.pop("password", None)

        for field, value in validated_data.items():
            setattr(instance, field, value)

        instance.save()

        if "role" in profile_data:
            instance.profile.role = profile_data["role"]
            instance.profile.save()

        return instance
