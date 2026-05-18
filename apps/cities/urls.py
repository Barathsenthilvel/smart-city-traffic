from django.urls import path

from . import views

app_name = "cities"

urlpatterns = [
    path("", views.CityListView.as_view(), name="list"),
    path("<int:pk>/", views.CityDetailView.as_view(), name="detail"),
]
