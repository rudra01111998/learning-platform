"""Practice models."""
from django.conf import settings
from django.db import models

from apps.core.models import TimeStampedModel
from apps.learning.models import Concept, Lesson


class Exercise(TimeStampedModel):
    lesson = models.ForeignKey(Lesson, on_delete=models.SET_NULL, null=True, blank=True, related_name="exercises")
    title = models.CharField(max_length=200, unique=True)
    prompt = models.TextField()
    language = models.CharField(max_length=32, default="python")
    starter_code = models.TextField(blank=True)
    # Learner-facing hint, shown on request in the practice UI. It should
    # nudge toward the idea, never contain the full solution.
    hint = models.TextField(blank=True)
    difficulty = models.CharField(max_length=32, default="easy")
    concepts = models.ManyToManyField(Concept, blank=True, related_name="exercises")

    def __str__(self):
        return self.title


class ExerciseTestCase(TimeStampedModel):
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name="test_cases")
    input_data = models.TextField()
    expected_output = models.TextField()
    is_hidden = models.BooleanField(default=False)
    explanation = models.TextField(blank=True)


class Submission(TimeStampedModel):
    class FeedbackKind(models.TextChoices):
        SYNTAX = "syntax", "Syntax"
        LOGIC = "logic", "Logic"
        RUNTIME = "runtime", "Runtime"
        TIMEOUT = "timeout", "Timeout"
        PASSED = "passed", "Passed"
        QUEUED = "queued", "Queued"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="submissions")
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name="submissions")
    code = models.TextField()
    status = models.CharField(max_length=32, default="queued")
    feedback_kind = models.CharField(max_length=32, choices=FeedbackKind.choices, default=FeedbackKind.QUEUED)
    score = models.FloatField(default=0)
    message = models.TextField(blank=True)
    line_number = models.PositiveIntegerField(null=True, blank=True)
    hint = models.TextField(blank=True)
    # Structured runner result, persisted so attempt history and progress
    # calculations use real data instead of recomputing or guessing.
    passed_tests = models.PositiveIntegerField(default=0)
    total_tests = models.PositiveIntegerField(default=0)
    test_results = models.JSONField(default=list, blank=True)
    stdout = models.TextField(blank=True)
    stderr = models.TextField(blank=True)
    duration_ms = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-created_at", "-id"]
