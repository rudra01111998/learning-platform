from django.test import TestCase
from rest_framework.test import APIClient


class AuthTests(TestCase):
    def test_register_and_login(self):
        client = APIClient()
        payload = {"name": "Test Learner", "email": "learner@example.com", "password": "Strong-pass-123"}
        register = client.post("/api/auth/register/", payload, format="json")
        self.assertEqual(register.status_code, 201)
        self.assertTrue(register.json()["access_token"])

        login = client.post(
            "/api/auth/login/",
            {"email": payload["email"], "password": payload["password"]},
            format="json",
        )
        self.assertEqual(login.status_code, 200)
        self.assertEqual(login.json()["user"]["email"], payload["email"])
