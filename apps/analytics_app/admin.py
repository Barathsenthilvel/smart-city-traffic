from django.contrib import admin

from .models import TrafficReport


@admin.register(TrafficReport)
class TrafficReportAdmin(admin.ModelAdmin):
    list_display = ("city", "report_date", "avg_congestion_score", "total_incidents")
    list_filter = ("city",)
    date_hierarchy = "report_date"
