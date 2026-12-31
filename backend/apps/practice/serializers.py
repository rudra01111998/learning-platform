"""Practice serializers."""

from rest_framework import serializers

from apps.practice.models import Exercise, ExerciseTestCase, Submission


class ExerciseTestCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExerciseTestCase
        fields = ["input_data", "expected_output", "is_hidden", "explanation"]


class ExerciseSerializer(serializers.ModelSerializer):
    concept_keys = serializers.SerializerMethodField()
    test_cases = serializers.SerializerMethodField()
    lesson_id = serializers.IntegerField(source="lesson.id", read_only=True, default=None)
    lesson_title = serializers.CharField(source="lesson.title", read_only=True, default="")

    class Meta:
        model = Exercise
        fields = [
            "id", "title", "prompt", "language", "starter_code", "hint",
            "difficulty", "concept_keys", "test_cases",
            "lesson_id", "lesson_title",
        ]

    def get_concept_keys(self, exercise):
        return list(exercise.concepts.values_list("key", flat=True))

    def get_test_cases(self, exercise):
        # Hidden tests are never sent to the frontend.
        visible = exercise.test_cases.filter(is_hidden=False)
        return ExerciseTestCaseSerializer(visible, many=True).data


class SubmissionCreateSerializer(serializers.Serializer):
    exercise_id = serializers.IntegerField()
    code = serializers.CharField(max_length=50_000)


class SubmissionFeedbackSerializer(serializers.ModelSerializer):
    exercise_id = serializers.IntegerField(source="exercise.id", read_only=True)
    exercise_title = serializers.CharField(source="exercise.title", read_only=True)

    class Meta:
        model = Submission
        fields = [
            "id", "exercise_id", "exercise_title", "status", "feedback_kind",
            "score", "message", "line_number", "hint", "passed_tests",
            "total_tests", "test_results", "stdout", "stderr",
            "duration_ms", "created_at",
        ]
