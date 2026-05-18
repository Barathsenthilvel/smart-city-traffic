from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from .models import TrafficReading, TrafficSensor


class SensorListView(LoginRequiredMixin, ListView):
    model = TrafficSensor
    template_name = "traffic/sensor_list.html"
    context_object_name = "sensors"
    paginate_by = 25


class ReadingListView(LoginRequiredMixin, ListView):
    model = TrafficReading
    template_name = "traffic/reading_list.html"
    context_object_name = "readings"
    paginate_by = 50
