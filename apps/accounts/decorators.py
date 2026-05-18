from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .roles import Role


def role_required(*roles):
    """Restrict view to users with one of the given roles (super admin always allowed)."""

    def decorator(view_func):
        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            user = request.user
            if user.is_super_admin or user.role in roles:
                return view_func(request, *args, **kwargs)
            raise PermissionDenied("You do not have permission to access this page.")

        return wrapper

    return decorator


def super_admin_required(view_func):
    return role_required(Role.SUPER_ADMIN)(view_func)


def city_admin_required(view_func):
    return role_required(Role.SUPER_ADMIN, Role.CITY_ADMIN)(view_func)
