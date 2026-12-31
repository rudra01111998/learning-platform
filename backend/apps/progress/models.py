"""Persistent per-user progress models.

Phase 2 replaces the Phase 1 demo summary with real rows:
- ``Enrolment``: a learner joined a learning path.
- ``LessonCompletion``: a learner finished a lesson.
- ``ConceptProgress``: rolling score/attempts per concept, updated from
  real exercise submissions.
"""

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models import TimeStampedModel
from apps.learning.models import Concept, LearningPath, Lesson


class Enrolment(TimeStampedModel):
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        COMPLETED = "completed", "Completed"
        PAUSED = "paused", "Paused"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="enrolments")
    path = models.ForeignKey(LearningPath, on_delete=models.CASCADE, related_name="enrolments")
    status = models.CharField(max_length=32, choices=Status.choices, default=Status.ACTIVE)
    started_at = models.DateTimeField(default=timezone.now)
    last_activity_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "path")
        ordering = ["-started_at", "-id"]


class LessonCompletion(TimeStampedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lesson_completions")
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="completions")
    completed_at = models.DateTimeField(default=timezone.now)

    class Meta:
        unique_together = ("user", "lesson")
        ordering = ["-completed_at", "-id"]


class ConceptProgress(TimeStampedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="concept_progress")
    path = models.ForeignKey(LearningPath, on_delete=models.CASCADE, related_name="concept_progress")
    concept = models.ForeignKey(Concept, on_delete=models.CASCADE, related_name="progress_records")
    # Rolling score (0-100) from real submissions; see services.record_submission.
    score = models.FloatField(default=0)
    best_score = models.FloatField(default=0)
    last_score = models.FloatField(default=0)
    attempts = models.PositiveIntegerField(default=0)
    error_kinds = models.JSONField(default=list, blank=True)
    last_attempt_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("user", "path", "concept")
