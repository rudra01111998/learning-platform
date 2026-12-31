"""Shared DRF permissions."""
from rest_framework.permissions import BasePermission


class IsBuilderOrAdmin(BasePermission):
    """Course-builder writes are for staff/builder users in later phases."""

    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and (request.user.is_staff or request.user.is_superuser))
