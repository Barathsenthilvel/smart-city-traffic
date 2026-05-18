from django.urls import path

from . import views

app_name = "simulation"

urlpatterns = [
    path("", views.SimulationListView.as_view(), name="list"),
    path("<int:pk>/", views.SimulationDetailView.as_view(), name="detail"),
]
