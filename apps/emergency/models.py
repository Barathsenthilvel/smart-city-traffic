from django.conf import settings
from django.db import models

from apps.cities.models import Zone


class EmergencyService(models.Model):
    class ServiceType(models.TextChoices):
        POLICE = "police", "Police"
        FIRE = "fire", "Fire"
        MEDICAL = "medical", "Medical"
        RESCUE = "rescue", "Rescue"

    name = models.CharField(max_length=150)
    service_type = models.CharField(max_length=20, choices=ServiceType.choices)
    contact_number = models.CharField(max_length=20)
    zone = models.ForeignKey(Zone, on_delete=models.SET_NULL, null=True, blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.get_service_type_display()})"


class EmergencyDispatch(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        DISPATCHED = "dispatched", "Dispatched"
        EN_ROUTE = "en_route", "En Route"
        ON_SCENE = "on_scene", "On Scene"
        RESOLVED = "resolved", "Resolved"

    service = models.ForeignKey(EmergencyService, on_delete=models.PROTECT, related_name="dispatches")
    reported_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    description = models.TextField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    priority = models.PositiveSmallIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Dispatch #{self.pk} — {self.status}"
