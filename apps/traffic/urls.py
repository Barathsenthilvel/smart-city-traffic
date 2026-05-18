from django.urls import path

from . import views

app_name = "traffic"

urlpatterns = [
    path("sensors/", views.SensorListView.as_view(), name="sensors"),
    path("readings/", views.ReadingListView.as_view(), name="readings"),
]
