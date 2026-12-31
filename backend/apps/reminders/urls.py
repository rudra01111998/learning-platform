from django.urls import path

from apps.reminders.views import ReminderListCreateView

urlpatterns = [path("", ReminderListCreateView.as_view(), name="reminder-list-create")]
