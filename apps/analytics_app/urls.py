from django.urls import path

from . import views

app_name = "analytics_app"

urlpatterns = [
    path("", views.AnalyticsDashboardView.as_view(), name="dashboard"),
    path("reports/", views.ReportListView.as_view(), name="reports"),
]
