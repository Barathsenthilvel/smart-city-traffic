from django.contrib import admin

from .models import TrafficSimulation


@admin.register(TrafficSimulation)
class TrafficSimulationAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "status", "created_by", "created_at")
    list_filter = ("status", "city")
    date_hierarchy = "created_at"
