from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient


class ReminderApiTests(TestCase):
    def test_create_reminder(self):
        user = get_user_model().objects.create_user(
            username="learner@example.com", email="learner@example.com", password="Strong-pass-123"
        )
        client = APIClient()
        client.force_authenticate(user)
        response = client.post(
            "/api/reminders/",
            {"title": "AI learning session", "days_of_week": ["Mon", "Tue"], "time_local": "19:45"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["title"], "AI learning session")
