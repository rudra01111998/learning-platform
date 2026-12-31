"""Progress controllers/views. Views stay thin; logic lives in services."""

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.learning.selectors import lesson_by_id
from apps.progress.selectors import enrolments_for_user, path_by_slug
from apps.progress.serializers import (
    EnrolmentCreateSerializer,
    EnrolmentSerializer,
    LessonCompletionSerializer,
    ProgressSummarySerializer,
)
from apps.progress.services import DEFAULT_PATH_SLUG, complete_lesson, enrol_user, progress_summary


class ProgressSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        path_slug = request.query_params.get("path_slug", DEFAULT_PATH_SLUG)
        summary = progress_summary(request.user, path_slug)
        if summary is None:
            return Response({"detail": "Learning path not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(ProgressSummarySerializer(summary).data)


class EnrolmentListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(EnrolmentSerializer(enrolments_for_user(request.user), many=True).data)

    def post(self, request):
        serializer = EnrolmentCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        path = path_by_slug(serializer.validated_data["path_slug"])
        if path is None:
            return Response({"detail": "Learning path not found."}, status=status.HTTP_404_NOT_FOUND)
        enrolment = enrol_user(request.user, path)
        return Response(EnrolmentSerializer(enrolment).data, status=status.HTTP_201_CREATED)


class LessonCompleteView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, lesson_id):
        lesson = lesson_by_id(lesson_id)
        if lesson is None:
            return Response({"detail": "Lesson not found."}, status=status.HTTP_404_NOT_FOUND)
        completion = complete_lesson(request.user, lesson)
        return Response(LessonCompletionSerializer(completion).data, status=status.HTTP_201_CREATED)
