from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView

from .models import EmergencyDispatch


class DispatchListView(LoginRequiredMixin, ListView):
    model = EmergencyDispatch
    template_name = "emergency/dispatch_list.html"
    context_object_name = "dispatches"
    paginate_by = 25
