from django.contrib import admin

from .models import City, Zone


class ZoneInline(admin.TabularInline):
    model = Zone
    extra = 0


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "country", "is_active")
    list_filter = ("is_active", "country")
    search_fields = ("name", "code")
    inlines = [ZoneInline]


@admin.register(Zone)
class ZoneAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "code")
    list_filter = ("city",)
