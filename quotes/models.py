
from django.db import models


class QuoteRequest(models.Model):
    EVENT_CHOICES = [
        ("catering", "Corporate catering"),
        ("dining", "Private dining or event"),
    ]

    name = models.CharField(max_length=100)
    company = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    event_type = models.CharField(max_length=20, choices=EVENT_CHOICES)
    event_date = models.DateField()
    headcount = models.PositiveIntegerField()
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company} - {self.name}"