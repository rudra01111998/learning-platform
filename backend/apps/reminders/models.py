"""Reminder settings model. Delivery channels are later phases."""
from django.conf import settings
from django.db import models

from apps.core.models import TimeStampedModel


class Reminder(TimeStampedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reminders")
    title = models.CharField(max_length=200)
    days_of_week = models.JSONField(default=list)
    time_local = models.CharField(max_length=8, default="19:45")
    timezone = models.CharField(max_length=64, default="Asia/Kolkata")
    channel = models.CharField(max_length=32, default="in_app")
    is_enabled = models.BooleanField(default=True)
