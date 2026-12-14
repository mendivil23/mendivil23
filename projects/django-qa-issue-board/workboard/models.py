from django.db import models


class Issue(models.Model):
    class Status(models.TextChoices):
        OPEN = "open", "Open"
        IN_REVIEW = "in_review", "In review"
        RESOLVED = "resolved", "Resolved"

    class Severity(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"

    title = models.CharField(max_length=120)
    status = models.CharField(max_length=12, choices=Status.choices)
    severity = models.CharField(max_length=6, choices=Severity.choices)

    class Meta:
        ordering = ["pk"]
