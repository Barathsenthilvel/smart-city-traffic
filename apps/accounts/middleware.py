from django.core.exceptions import PermissionDenied
from django.urls import resolve

from .roles import Role, role_can_access_app


class RoleAccessMiddleware:
    """
    Enforce role-based access to application URL namespaces.
    Skips admin, static, media, login, and logout routes.
    """

    EXEMPT_NAMESPACES = {"admin", "accounts"}
    EXEMPT_URL_NAMES = {"login", "logout"}

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated and not request.user.is_superuser:
            user = request.user
            if user.is_super_admin:
                return self.get_response(request)

            try:
                match = resolve(request.path_info)
            except Exception:
                return self.get_response(request)

            app_name = match.app_name
            url_name = match.url_name

            if app_name in self.EXEMPT_NAMESPACES:
                return self.get_response(request)

            if app_name and not role_can_access_app(user.role, app_name):
                raise PermissionDenied(
                    f"Role '{user.get_role_display()}' cannot access this section."
                )

        return self.get_response(request)
