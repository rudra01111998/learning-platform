from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import SimpleTestCase, TestCase
from rest_framework.test import APIClient

from apps.learning.models import LearningPath, Lesson
from apps.practice.models import Exercise, Submission
from apps.progress.models import ConceptProgress, Enrolment, LessonCompletion
from apps.progress.services import progress_summary, record_submission, summarise_attempts


class ProgressScoringRuleTests(SimpleTestCase):
    def test_weak_area_calculation(self):
        concepts = summarise_attempts([
            {"concept_key": "python.dictionaries", "title": "Dictionaries", "scores": [40, 50], "attempts": 3, "errors": ["logic"]},
            {"concept_key": "python.variables", "title": "Variables", "scores": [90, 100], "attempts": 2, "errors": []},
            {"concept_key": "python.loops", "title": "Loops", "scores": [], "attempts": 0, "errors": []},
        ])
        by_key = {c["concept_key"]: c for c in concepts}
        self.assertEqual(by_key["python.dictionaries"]["status"], "weak")
        self.assertEqual(by_key["python.variables"]["status"], "strong")
        self.assertEqual(by_key["python.loops"]["status"], "not_started")


class PersistentProgressTests(TestCase):
    def setUp(self):
        call_command("seed_learning_data", verbosity=0)
        # Seed must stay idempotent.
        call_command("seed_learning_data", verbosity=0)
        self.user = get_user_model().objects.create_user(
            username="learner@example.com", email="learner@example.com", password="Strong-pass-123"
        )
        self.client = APIClient()
        self.client.force_authenticate(self.user)
        self.path = LearningPath.objects.get(slug="ai-foundations-12-weeks")

    def test_summary_uses_real_data_not_demo(self):
        summary = progress_summary(self.user)
        self.assertFalse(summary["enrolled"])
        self.assertEqual(summary["completed_lessons"], 0)
        self.assertEqual(summary["total_lessons"], 26)  # 8 Week 1 + 8 Week 2 lessons + 10 module starters
        self.assertEqual(summary["completion_percent"], 0.0)
        self.assertEqual(summary["current_streak_days"], 0)
        self.assertTrue(all(c["attempts"] == 0 for c in summary["concepts"]))
        # Today's task points at Week 1 Day 1 for a fresh learner.
        self.assertIn("Week 1 Day 1", summary["today_task"])
        self.assertIsNotNone(summary["today_lesson_id"])

    def test_enrol_and_complete_lesson_via_api(self):
        enrol = self.client.post(
            "/api/progress/enrolments/", {"path_slug": self.path.slug}, format="json"
        )
        self.assertEqual(enrol.status_code, 201)
        self.assertTrue(Enrolment.objects.filter(user=self.user, path=self.path).exists())

        lesson = Lesson.objects.filter(module__path=self.path).order_by("module__week_number").first()
        complete = self.client.post(f"/api/progress/lessons/{lesson.id}/complete/")
        self.assertEqual(complete.status_code, 201)
        # Completing twice is idempotent.
        self.client.post(f"/api/progress/lessons/{lesson.id}/complete/")
        self.assertEqual(LessonCompletion.objects.filter(user=self.user).count(), 1)

        summary = self.client.get("/api/progress/summary/").json()
        self.assertTrue(summary["enrolled"])
        self.assertEqual(summary["completed_lessons"], 1)
        self.assertGreater(summary["completion_percent"], 0)
        self.assertEqual(summary["current_streak_days"], 1)

    def test_submission_updates_concept_progress_and_weak_areas(self):
        exercise = Exercise.objects.get(title="Count words in a sentence")
        submission = Submission.objects.create(
            user=self.user, exercise=exercise, code="def count_words(s):\n    return {}\n",
            status="checked", feedback_kind="logic", score=0,
            passed_tests=0, total_tests=2,
        )
        record_submission(submission)
        dictionaries = ConceptProgress.objects.get(user=self.user, concept__key="python.dictionaries")
        self.assertEqual(dictionaries.attempts, 1)
        self.assertEqual(dictionaries.score, 0)
        self.assertEqual(dictionaries.error_kinds, ["logic"])

        summary = progress_summary(self.user)
        by_key = {c["concept_key"]: c for c in summary["concepts"]}
        self.assertEqual(by_key["python.dictionaries"]["status"], "weak")
        self.assertIn("python.dictionaries", {c["concept_key"] for c in summary["weak_areas"]})
        self.assertEqual(summary["total_submissions"], 1)

    def test_unknown_path_returns_404(self):
        response = self.client.get("/api/progress/summary/?path_slug=nope")
        self.assertEqual(response.status_code, 404)
