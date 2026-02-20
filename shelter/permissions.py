from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrReadOnly(BasePermission):
    """
    Każdy zalogowany może czytać (GET/HEAD/OPTIONS) to jest git .
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class IsAdminOnly(BasePermission):
    """Tylko admin (staff/superuser) ma dostęp."""
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_staff)