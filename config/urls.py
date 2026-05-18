"""
Root URL configuration for smart_city_dashboard.
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.dashboard.urls")),
    path("accounts/", include("apps.accounts.urls")),
    path("cities/", include("apps.cities.urls")),
    path("traffic/", include("apps.traffic.urls")),
    path("emergency/", include("apps.emergency.urls")),
    path("incidents/", include("apps.incidents.urls")),
    path("analytics/", include("apps.analytics_app.urls")),
    path("simulation/", include("apps.simulation.urls")),
    path("notifications/", include("apps.notifications.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

    try:
        import debug_toolbar

        urlpatterns = [
            path("__debug__/", include(debug_toolbar.urls)),
        ] + urlpatterns
    except ImportError:
        pass
