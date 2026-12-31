"""Learning controllers/views. Views stay thin; queries live in selectors."""
from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.learning.selectors import lesson_by_id, path_by_slug, published_paths
from apps.learning.serializers import LearningPathSerializer, LessonSerializer


class LearningPathListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(LearningPathSerializer(published_paths(), many=True).data)


class LearningPathDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        path = path_by_slug(slug)
        if not path:
            return Response({"detail": "Learning path not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(LearningPathSerializer(path).data)


class LessonDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, lesson_id):
        lesson = lesson_by_id(lesson_id)
        if not lesson:
            return Response({"detail": "Lesson not found."}, status=status.HTTP_404_NOT_FOUND)
        return Response(LessonSerializer(lesson).data)
