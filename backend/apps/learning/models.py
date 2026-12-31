"""Learning content models. Paths are data, not hard-coded screens."""
from django.db import models

from apps.core.models import TimeStampedModel


class Concept(TimeStampedModel):
    key = models.CharField(max_length=120, unique=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.key


class LearningPath(TimeStampedModel):
    slug = models.SlugField(max_length=120, unique=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    level = models.CharField(max_length=64, default="beginner")
    estimated_weeks = models.PositiveIntegerField(default=12)
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Module(TimeStampedModel):
    path = models.ForeignKey(LearningPath, on_delete=models.CASCADE, related_name="modules")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    week_number = models.PositiveIntegerField()
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "week_number"]


class Lesson(TimeStampedModel):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=200)
    summary = models.TextField(blank=True)
    content_markdown = models.TextField(blank=True)
    estimated_minutes = models.PositiveIntegerField(default=30)
    sort_order = models.PositiveIntegerField(default=0)
    concepts = models.ManyToManyField(Concept, blank=True, related_name="lessons")

    class Meta:
        ordering = ["sort_order", "id"]
