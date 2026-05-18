"""
WebSocket URL routing for Django Channels.
"""
from django.urls import path

from apps.dashboard.consumers import DashboardConsumer
from apps.notifications.consumers import NotificationConsumer

websocket_urlpatterns = [
    path("ws/dashboard/", DashboardConsumer.as_asgi()),
    path("ws/notifications/", NotificationConsumer.as_asgi()),
]
