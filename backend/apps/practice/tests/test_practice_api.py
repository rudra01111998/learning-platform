from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

from apps.practice.models import Exercise, Submission
from apps.progress.models import ConceptProgress

RUNNER_PASSED = {
    "status": "checked",
    "feedback_kind": "passed",
    "score": 100.0,
    "message": "All test cases passed. Well done!",
    "line_number": None,
    "hint": "Explain your solution aloud.",
    "passed_tests": 3,
    "total_tests": 3,
    "test_results": [{"index": 0, "is_hidden": False, "status": "passed"}],
    "stdout": "",
    "stderr": "",
    "duration_ms": 12,
}


class PracticeApiTests(TestCase):
    def setUp(self):
        call_command("seed_learning_data", verbosity=0)
        self.user = get_user_model().objects.create_user(
            username="learner@example.com", email="learner@example.com", password="Strong-pass-123"
        )
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.exercise = Exercise.objects.get(title="Sum a list of numbers")

    def submit(self, code):
        return self.client.post(
            "/api/practice/submissions/",
            {"exercise_id": self.exercise.id, "code": code},
            format="json",
        )

    def test_syntax_feedback(self):
        response = self.submit("def sum_numbers(numbers)\n    return 0\n")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["feedback_kind"], "syntax")
        self.assertEqual(response.json()["line_number"], 1)

    @override_settings(CODE_RUNNER_URL="")
    def test_runner_unavailable_queues_gracefully(self):
        response = self.submit("def sum_numbers(numbers):\n    return 0\n")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["feedback_kind"], "queued")
        # Queued attempts are saved but must not punish progress scores.
        self.assertEqual(Submission.objects.count(), 1)
        self.assertFalse(ConceptProgress.objects.filter(user=self.user).exists())

    @patch("apps.practice.services.run_code_via_runner", return_value=RUNNER_PASSED)
    def test_runner_result_is_persisted_and_updates_progress(self, mock_runner):
        response = self.submit(
            "def sum_numbers(numbers):\n    total = 0\n    for n in numbers:\n        total += n\n    return total\n"
        )
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data["feedback_kind"], "passed")
        self.assertEqual(data["passed_tests"], 3)
        self.assertEqual(data["total_tests"], 3)
        mock_runner.assert_called_once()

        submission = Submission.objects.get()
        self.assertEqual(submission.score, 100.0)
        self.assertEqual(submission.test_results[0]["status"], "passed")

        lists = ConceptProgress.objects.get(user=self.user, concept__key="python.lists")
        self.assertEqual(lists.attempts, 1)
        self.assertEqual(lists.score, 100.0)

    @patch("apps.practice.services.run_code_via_runner", return_value=RUNNER_PASSED)
    def test_submission_history_is_per_user(self, _mock_runner):
        self.submit("def sum_numbers(numbers):\n    return 6\n")
        history = self.client.get("/api/practice/submissions/")
        self.assertEqual(history.status_code, 200)
        self.assertEqual(len(history.json()), 1)

        other = get_user_model().objects.create_user(
            username="other@example.com", email="other@example.com", password="Strong-pass-123"
        )
        self.client.force_authenticate(other)
        self.assertEqual(self.client.get("/api/practice/submissions/").json(), [])
