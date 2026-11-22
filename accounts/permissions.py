from rest_framework.permissions import BasePermission


class IsAdmin(BasePermission):
    message = "Only Administrators can perform this action."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role == 'ADMIN'
        )


class IsEngineer(BasePermission):
    message = "Only Engineers can perform this action."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role == 'ENGINEER'
        )


class IsSupervisor(BasePermission):
    message = "Only Supervisors can perform this action."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role == 'SUPERVISOR'
        )