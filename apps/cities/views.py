from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView, ListView

from .models import City


class CityListView(LoginRequiredMixin, ListView):
    model = City
    template_name = "cities/city_list.html"
    context_object_name = "cities"
    paginate_by = 20


class CityDetailView(LoginRequiredMixin, DetailView):
    model = City
    template_name = "cities/city_detail.html"
    context_object_name = "city"
