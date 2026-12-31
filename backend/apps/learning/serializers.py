"""Learning serializers."""
from rest_framework import serializers

from apps.learning.models import LearningPath, Lesson, Module


class LessonSerializer(serializers.ModelSerializer):
    concept_keys = serializers.SerializerMethodField()

    class Meta:
        model = Lesson
        fields = ["id", "title", "summary", "content_markdown", "estimated_minutes", "concept_keys"]

    def get_concept_keys(self, lesson):
        return list(lesson.concepts.values_list("key", flat=True))


class ModuleSerializer(serializers.ModelSerializer):
    lessons = LessonSerializer(many=True, read_only=True)

    class Meta:
        model = Module
        fields = ["id", "week_number", "title", "description", "lessons"]


class LearningPathSerializer(serializers.ModelSerializer):
    modules = ModuleSerializer(many=True, read_only=True)

    class Meta:
        model = LearningPath
        fields = ["id", "slug", "title", "description", "level", "estimated_weeks", "modules"]
