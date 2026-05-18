from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, TemplateView

from .models import TrafficReport


class AnalyticsDashboardView(LoginRequiredMixin, TemplateView):
    template_name = "analytics_app/dashboard.html"


class ReportListView(LoginRequiredMixin, ListView):
    model = TrafficReport
    template_name = "analytics_app/report_list.html"
    context_object_name = "reports"
    paginate_by = 30
