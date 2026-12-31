from django.core.management import call_command
from django.test import TestCase
from rest_framework.test import APIClient


class LearningApiTests(TestCase):
    def test_seed_creates_ai_and_node_react_paths(self):
        call_command("seed_learning_data", verbosity=0)
        response = APIClient().get("/api/learning-paths/")
        self.assertEqual(response.status_code, 200)
        slugs = {path["slug"] for path in response.json()}
        self.assertIn("ai-foundations-12-weeks", slugs)
        self.assertIn("node-react-starter", slugs)
