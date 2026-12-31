"""Practice controllers/views."""

from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.practice.selectors import (
    exercise_by_id,
    exercises,
    submission_for_user,
    submissions_for_user,
)
from apps.practice.serializers import (
    ExerciseSerializer,
    SubmissionCreateSerializer,
    SubmissionFeedbackSerializer,
)
from apps.practice.services import create_submission


class ExerciseListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(ExerciseSerializer(exercises(), many=True).data)


class ExerciseDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, exercise_id):
        exercise = exercise_by_id(exercise_id)
        if not exercise:
            return Response({"detail": "Exercise not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(ExerciseSerializer(exercise).data)


class SubmissionListCreateView(APIView):
    """POST creates + checks a submission; GET lists the learner's attempts."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        exercise_id = request.query_params.get("exercise_id")
        queryset = submissions_for_user(request.user, exercise_id)[:100]
        return Response(SubmissionFeedbackSerializer(queryset, many=True).data)

    def post(self, request):
        serializer = SubmissionCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        exercise = exercise_by_id(serializer.validated_data["exercise_id"])
        if not exercise:
            return Response({"detail": "Exercise not found."}, status=status.HTTP_404_NOT_FOUND)
        submission = create_submission(request.user, exercise, serializer.validated_data["code"])
        return Response(SubmissionFeedbackSerializer(submission).data, status=status.HTTP_201_CREATED)


# Backwards-compatible name used in Phase 1.
SubmissionCreateView = SubmissionListCreateView


class SubmissionDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, submission_id):
        submission = submission_for_user(request.user, submission_id)
        if not submission:
            return Response({"detail": "Submission not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(SubmissionFeedbackSerializer(submission).data)
