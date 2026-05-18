from django.contrib import admin

from .models import TrafficReading, TrafficSensor


@admin.register(TrafficSensor)
class TrafficSensorAdmin(admin.ModelAdmin):
    list_display = ("sensor_id", "name", "zone", "is_active")
    list_filter = ("is_active", "zone__city")


@admin.register(TrafficReading)
class TrafficReadingAdmin(admin.ModelAdmin):
    list_display = ("sensor", "vehicle_count", "average_speed", "congestion_level", "recorded_at")
    list_filter = ("congestion_level",)
    date_hierarchy = "recorded_at"
