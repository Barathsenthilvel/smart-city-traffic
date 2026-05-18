from django.urls import path

from . import views

app_name = "emergency"

urlpatterns = [
    path("dispatches/", views.DispatchListView.as_view(), name="dispatches"),
]
