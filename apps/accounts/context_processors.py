from .roles import get_menu_items_for_role


def role_navigation(request):
    if not request.user.is_authenticated:
        return {}
    role = getattr(request.user, "role", "")
    return {
        "role_menu_sections": get_menu_items_for_role(role),
        "user_role_display": request.user.get_role_display(),
    }
