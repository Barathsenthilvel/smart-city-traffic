from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

from apps.cities.models import City
from apps.emergency.models import EmergencyDispatch
from apps.incidents.models import Incident
from apps.notifications.models import Notification
from apps.traffic.models import TrafficSensor


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["stats"] = {
            "cities": City.objects.filter(is_active=True).count(),
            "sensors": TrafficSensor.objects.filter(is_active=True).count(),
            "open_incidents": Incident.objects.exclude(
                status__in=[Incident.Status.RESOLVED, Incident.Status.CLOSED]
            ).count(),
            "active_dispatches": EmergencyDispatch.objects.exclude(
                status=EmergencyDispatch.Status.RESOLVED
            ).count(),
            "unread_notifications": Notification.objects.filter(
                recipient=self.request.user, is_read=False
            ).count(),
        }
        return context


class OverviewView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard/overview.html"
