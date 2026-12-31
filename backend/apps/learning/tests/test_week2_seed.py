"""Week 2 seed content tests.

Same contract as Week 1: sample solutions and common wrong solutions
live only in the seed content module (never in the database/API).
These tests execute that trusted seed code directly, mirroring the
code runner's semantics: the exercise function is the last top-level
``def`` and the module is imported (``__name__`` is not ``__main__``),
so class-first starters and the ``__main__`` guard behave as they do
in the runner.
"""
import ast
import math

from django.core.management import call_command
from django.test import TestCase

from apps.learning.models import LearningPath, Lesson
from apps.learning.seed_content import week1, week2
from apps.practice.models import Exercise
from apps.practice.runner_client import _function_name_from_starter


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
    tree = ast.parse(code)
    names = [node.name for node in tree.body if isinstance(node, ast.FunctionDef)]
    namespace = {"__name__": "__learner__"}
    try:
        exec(compile(code, "<seed-solution>", "exec"), namespace)
    except Exception:
        return [False] * len(tests)
    function = namespace[names[-1]]
    results = []
    for input_data, expected, _hidden, _explanation in tests:
        try:
            actual = function(_parse(input_data))
            results.append(_matches(actual, _parse(expected)))
        except Exception:
            results.append(False)
    return results


class Week2SeedContentTests(TestCase):
    def test_every_solution_passes_and_wrong_code_fails(self):
        self.assertGreaterEqual(len(week2.EXERCISES), 16)
        for item in week2.EXERCISES:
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

    def test_starter_names_exercise_function_not_method(self):
        # Class-first starters must resolve to the exercise function,
        # never to __init__ or another method.
        for item in week2.EXERCISES:
            with self.subTest(exercise=item["title"]):
                name = _function_name_from_starter(item["starter_code"])
                self.assertIsNotNone(name)
                self.assertNotIn(name, {"__init__", "__str__", "describe", "deposit"})

    def test_seed_twice_is_idempotent_with_week2_content(self):
        call_command("seed_learning_data", verbosity=0)
        call_command("seed_learning_data", verbosity=0)

        path = LearningPath.objects.get(slug="ai-foundations-12-weeks")
        week2_lessons = Lesson.objects.filter(
            module__path=path, module__week_number=2
        ).order_by("sort_order")
        self.assertEqual(week2_lessons.count(), len(week2.LESSONS))
        self.assertEqual(
            week2_lessons.first().title,
            "Week 2: Classes and Objects",
        )
        for lesson in week2_lessons:
            self.assertIn("## Common mistakes", lesson.content_markdown)
            self.assertIn("## Small task", lesson.content_markdown)
            self.assertTrue(lesson.exercises.exists(), lesson.title)

        self.assertEqual(
            Exercise.objects.count(),
            len(week1.EXERCISES) + len(week2.EXERCISES),
        )
        week2_exercises = Exercise.objects.filter(lesson__module__week_number=2)
        self.assertEqual(week2_exercises.count(), len(week2.EXERCISES))
        for exercise in week2_exercises:
            self.assertTrue(exercise.hint, exercise.title)
            self.assertIsNotNone(exercise.lesson, exercise.title)
            self.assertTrue(exercise.test_cases.filter(is_hidden=False).exists())
            self.assertTrue(exercise.test_cases.filter(is_hidden=True).exists())
