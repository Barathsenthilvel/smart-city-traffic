from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, ListView

from .models import TrafficSimulation


class SimulationListView(LoginRequiredMixin, ListView):
    model = TrafficSimulation
    template_name = "simulation/simulation_list.html"
    context_object_name = "simulations"
    paginate_by = 20


class SimulationDetailView(LoginRequiredMixin, DetailView):
    model = TrafficSimulation
    template_name = "simulation/simulation_detail.html"
    context_object_name = "simulation"
