"""Role definitions and access control for the Smart City dashboard."""

from django.db import models


class Role(models.TextChoices):
    SUPER_ADMIN = "super_admin", "Super Admin"
    CITY_ADMIN = "city_admin", "City Admin"
    TRAFFIC_OFFICER = "traffic_officer", "Traffic Officer"
    EMERGENCY_OFFICER = "emergency_officer", "Emergency Officer"
    INCIDENT_OFFICER = "incident_officer", "Incident Officer"
    ANALYTICS_OFFICER = "analytics_officer", "Analytics Officer"


# URL namespaces each role may access (super admin has all)
ROLE_APP_ACCESS = {
    Role.SUPER_ADMIN: {
        "dashboard",
        "cities",
        "traffic",
        "emergency",
        "incidents",
        "analytics_app",
        "simulation",
        "notifications",
        "accounts",
        "admin",
    },
    Role.CITY_ADMIN: {
        "dashboard",
        "cities",
        "traffic",
        "emergency",
        "incidents",
        "analytics_app",
        "notifications",
        "accounts",
    },
    Role.TRAFFIC_OFFICER: {
        "dashboard",
        "traffic",
        "simulation",
        "notifications",
        "accounts",
    },
    Role.EMERGENCY_OFFICER: {
        "dashboard",
        "emergency",
        "notifications",
        "accounts",
    },
    Role.INCIDENT_OFFICER: {
        "dashboard",
        "incidents",
        "notifications",
        "accounts",
    },
    Role.ANALYTICS_OFFICER: {
        "dashboard",
        "analytics_app",
        "notifications",
        "accounts",
    },
}


def role_can_access_app(role: str, app_name: str) -> bool:
    if not app_name:
        return True
    if role == Role.SUPER_ADMIN:
        return True
    allowed = ROLE_APP_ACCESS.get(role, set())
    return app_name in allowed


def get_menu_items_for_role(role: str) -> list[dict]:
    """Return sidebar menu sections for a role."""
    all_items = {
        "dashboard": {
            "section": "Overview",
            "items": [
                {"label": "Dashboard", "url_name": "dashboard:home", "icon": "speedometer2"},
                {"label": "System Overview", "url_name": "dashboard:overview", "icon": "activity"},
            ],
        },
        "cities": {
            "section": "City Management",
            "items": [
                {"label": "Cities", "url_name": "cities:list", "icon": "buildings"},
            ],
        },
        "traffic": {
            "section": "Traffic",
            "items": [
                {"label": "Traffic Sensors", "url_name": "traffic:sensors", "icon": "signpost-split"},
                {"label": "Readings", "url_name": "traffic:readings", "icon": "bar-chart"},
            ],
        },
        "incidents": {
            "section": "Incidents",
            "items": [
                {"label": "Incidents", "url_name": "incidents:list", "icon": "exclamation-triangle"},
            ],
        },
        "emergency": {
            "section": "Emergency",
            "items": [
                {"label": "Dispatches", "url_name": "emergency:dispatches", "icon": "hospital"},
            ],
        },
        "analytics_app": {
            "section": "Analytics",
            "items": [
                {"label": "Analytics", "url_name": "analytics_app:dashboard", "icon": "graph-up-arrow"},
                {"label": "Reports", "url_name": "analytics_app:reports", "icon": "file-earmark-bar-graph"},
            ],
        },
        "simulation": {
            "section": "Simulation",
            "items": [
                {"label": "Simulations", "url_name": "simulation:list", "icon": "cpu"},
            ],
        },
        "notifications": {
            "section": "Alerts",
            "items": [
                {"label": "Notifications", "url_name": "notifications:list", "icon": "bell"},
            ],
        },
    }

    allowed = ROLE_APP_ACCESS.get(role, set())
    if role == Role.SUPER_ADMIN:
        allowed = set(all_items.keys())

    menus = []
    seen_sections = set()
    order = [
        "dashboard",
        "cities",
        "traffic",
        "incidents",
        "emergency",
        "analytics_app",
        "simulation",
        "notifications",
    ]
    for key in order:
        if key in allowed and key in all_items:
            block = all_items[key]
            if block["section"] not in seen_sections:
                menus.append({"section": block["section"], "items": []})
                seen_sections.add(block["section"])
            menus[-1]["items"].extend(block["items"])

    return menus
