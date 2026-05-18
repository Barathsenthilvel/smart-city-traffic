"""Global template context processors."""

from django.conf import settings


def site_settings(request):
    return {
        "SITE_NAME": getattr(settings, "SITE_NAME", "Smart City Dashboard"),
        "SITE_VERSION": getattr(settings, "SITE_VERSION", "1.0.0"),
    }
