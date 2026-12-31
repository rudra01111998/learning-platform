"""Week 1 seed content tests.

The sample solutions and common wrong solutions live only in the seed
content module (never in the database/API). These tests execute that
trusted seed code directly to prove every exercise is solvable as
specified and that a typical wrong approach fails at least one test —
mirroring the code runner's literal input/expected semantics.
"""
import ast
import math

from django.core.management import call_command
from django.test import TestCase

from apps.learning.models import LearningPath, Lesson
from apps.learning.seed_content import week1, week2
from apps.practice.models import Exercise


def _parse(text):
    try:
        return ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return text


def _matches(actual, expected):
    if isinstance(actual, float) or isinstance(expected, float):
        try:
            return math.isclose(float(actual), float(expected), rel_tol=1e-9, abs_tol=1e-9)
        except (TypeError, ValueError):
            return False
    return actual == expected


def _run(code, tests):
    """Return list of bool pass/fail per test; errors count as failures."""
    namespace = {}
    try:
        exec(compile(code, "<seed-solution>", "exec"), namespace)
    except Exception:
        return [False] * len(tests)
    function = next(
        (value for value in namespace.values() if callable(value)), None
    )
    results = []
    for input_data, expected, _hidden, _explanation in tests:
        try:
            actual = function(_parse(input_data))
            results.append(_matches(actual, _parse(expected)))
        except Exception:
            results.append(False)
    return results


class Week1SeedContentTests(TestCase):
    def test_every_solution_passes_and_wrong_code_fails(self):
        self.assertGreaterEqual(len(week1.EXERCISES), 12)
        for item in week1.EXERCISES:
            with self.subTest(exercise=item["title"]):
                self.assertTrue(item["hint"])
                self.assertTrue(any(not t[2] for t in item["tests"]), "needs a visible test")
                self.assertTrue(any(t[2] for t in item["tests"]), "needs a hidden test")
                self.assertEqual(
                    _run(item["solution"], item["tests"]),
                    [True] * len(item["tests"]),
                    "sample solution must pass every test",
                )
                self.assertIn(
                    False,
                    _run(item["wrong_code"], item["tests"]),
                    "common wrong solution must fail at least one test",
                )

    def test_seed_twice_is_idempotent_with_week1_content(self):
        call_command("seed_learning_data", verbosity=0)
        call_command("seed_learning_data", verbosity=0)

        path = LearningPath.objects.get(slug="ai-foundations-12-weeks")
        week1_lessons = Lesson.objects.filter(
            module__path=path, module__week_number=1
        ).order_by("sort_order")
        self.assertEqual(week1_lessons.count(), len(week1.LESSONS))
        self.assertEqual(
            week1_lessons.first().title,
            "Week 1 Day 1: Variables, Types and Input/Output",
        )
        for lesson in week1_lessons:
            self.assertIn("## Common mistakes", lesson.content_markdown)
            self.assertIn("## Small task", lesson.content_markdown)
            self.assertTrue(lesson.exercises.exists(), lesson.title)

        self.assertEqual(
            Exercise.objects.count(),
            len(week1.EXERCISES) + len(week2.EXERCISES),
        )
        for exercise in Exercise.objects.all():
            self.assertTrue(exercise.hint, exercise.title)
            self.assertIsNotNone(exercise.lesson, exercise.title)
            self.assertTrue(exercise.test_cases.filter(is_hidden=False).exists())
            self.assertTrue(exercise.test_cases.filter(is_hidden=True).exists())
