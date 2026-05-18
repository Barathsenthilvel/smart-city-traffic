from django.db import models

from apps.cities.models import Zone


class TrafficSensor(models.Model):
    zone = models.ForeignKey(Zone, on_delete=models.CASCADE, related_name="sensors")
    name = models.CharField(max_length=100)
    sensor_id = models.CharField(max_length=50, unique=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sensor_id"]

    def __str__(self):
        return f"{self.sensor_id} ({self.zone})"


class TrafficReading(models.Model):
    class CongestionLevel(models.TextChoices):
        LOW = "low", "Low"
        MODERATE = "moderate", "Moderate"
        HIGH = "high", "High"
        SEVERE = "severe", "Severe"

    sensor = models.ForeignKey(TrafficSensor, on_delete=models.CASCADE, related_name="readings")
    vehicle_count = models.PositiveIntegerField(default=0)
    average_speed = models.FloatField(help_text="km/h")
    congestion_level = models.CharField(
        max_length=20,
        choices=CongestionLevel.choices,
        default=CongestionLevel.LOW,
    )
    recorded_at = models.DateTimeField(db_index=True)

    class Meta:
        ordering = ["-recorded_at"]
        indexes = [
            models.Index(fields=["sensor", "-recorded_at"]),
        ]

    def __str__(self):
        return f"{self.sensor.sensor_id} @ {self.recorded_at}"
