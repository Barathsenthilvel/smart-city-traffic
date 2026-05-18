from django import template

from apps.accounts.roles import role_can_access_app

register = template.Library()


@register.filter
def can_access_app(user, app_name):
    if not user.is_authenticated:
        return False
    return user.can_access_app(app_name)


@register.simple_tag
def user_has_role(user, *roles):
    return user.is_authenticated and user.has_role(*roles)
