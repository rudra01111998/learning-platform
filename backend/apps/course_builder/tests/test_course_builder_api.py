from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient


class CourseBuilderApiTests(TestCase):
    def test_create_dynamic_node_react_path(self):
        user = get_user_model().objects.create_user(
            username="builder@example.com", email="builder@example.com", password="Strong-pass-123"
        )
        client = APIClient()
        client.force_authenticate(user)
        response = client.post(
            "/api/course-builder/paths/",
            {
                "title": "Node and React Path",
                "description": "Dynamic path test",
                "estimated_weeks": 5,
                "module_titles": ["JavaScript Core", "React Basics"],
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["slug"], "node-and-react-path")
        self.assertEqual(len(response.json()["modules"]), 2)
