from django.db import models

from apps.cities.models import City


class TrafficReport(models.Model):
    """Aggregated traffic analytics report per city."""

    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name="traffic_reports")
    report_date = models.DateField()
    avg_congestion_score = models.FloatField(default=0.0)
    peak_hour = models.TimeField(null=True, blank=True)
    total_incidents = models.PositiveIntegerField(default=0)
    data = models.JSONField(default=dict, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("city", "report_date")
        ordering = ["-report_date"]

    def __str__(self):
        return f"{self.city.name} — {self.report_date}"
