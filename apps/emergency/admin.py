from django.contrib import admin

from .models import EmergencyDispatch, EmergencyService


@admin.register(EmergencyService)
class EmergencyServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "service_type", "zone", "is_available")
    list_filter = ("service_type", "is_available")


@admin.register(EmergencyDispatch)
class EmergencyDispatchAdmin(admin.ModelAdmin):
    list_display = ("id", "service", "status", "priority", "created_at")
    list_filter = ("status", "priority")
    date_hierarchy = "created_at"
