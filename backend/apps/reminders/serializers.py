"""Reminder serializers."""
from rest_framework import serializers

from apps.reminders.models import Reminder


class ReminderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reminder
        fields = ["id", "title", "days_of_week", "time_local", "timezone", "channel", "is_enabled"]
        read_only_fields = ["id"]
