"""Reminder read queries."""
from apps.reminders.models import Reminder


def reminders_for_user(user):
    return Reminder.objects.filter(user=user).order_by("time_local", "id")
