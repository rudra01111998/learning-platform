"""Progress serializers."""

from rest_framework import serializers

from apps.progress.models import Enrolment, LessonCompletion


class ConceptProgressSerializer(serializers.Serializer):
    concept_key = serializers.CharField()
    title = serializers.CharField()
    score = serializers.FloatField()
    attempts = serializers.IntegerField()
    status = serializers.CharField()
    suggestion = serializers.CharField()


class ProgressSummarySerializer(serializers.Serializer):
    path_slug = serializers.CharField()
    enrolled = serializers.BooleanField()
    completion_percent = serializers.FloatField()
    completed_lessons = serializers.IntegerField()
    total_lessons = serializers.IntegerField()
    total_submissions = serializers.IntegerField()
    passed_submissions = serializers.IntegerField()
    current_streak_days = serializers.IntegerField()
    today_task = serializers.CharField()
    today_lesson_id = serializers.IntegerField(allow_null=True)
    today_lesson_title = serializers.CharField(allow_blank=True)
    concepts = ConceptProgressSerializer(many=True)
    weak_areas = ConceptProgressSerializer(many=True)


class EnrolmentSerializer(serializers.ModelSerializer):
    path_slug = serializers.CharField(source="path.slug", read_only=True)
    path_title = serializers.CharField(source="path.title", read_only=True)

    class Meta:
        model = Enrolment
        fields = [
            "id", "path_slug", "path_title", "status",
            "started_at", "last_activity_at", "completed_at",
        ]


class EnrolmentCreateSerializer(serializers.Serializer):
    path_slug = serializers.SlugField()


class LessonCompletionSerializer(serializers.ModelSerializer):
    lesson_id = serializers.IntegerField(source="lesson.id", read_only=True)
    lesson_title = serializers.CharField(source="lesson.title", read_only=True)

    class Meta:
        model = LessonCompletion
        fields = ["id", "lesson_id", "lesson_title", "completed_at"]
