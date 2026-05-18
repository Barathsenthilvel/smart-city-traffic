from django.db import models


class DashboardWidget(models.Model):
    """Configurable dashboard widget placement."""

    name = models.CharField(max_length=100)
    widget_type = models.CharField(max_length=50)
    position = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["position"]

    def __str__(self):
        return self.name
