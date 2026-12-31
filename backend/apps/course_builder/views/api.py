"""Course-builder controllers/views."""
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.course_builder.permissions import CanBuildCourse
from apps.course_builder.serializers import LearningPathCreateSerializer
from apps.course_builder.services import create_learning_path
from apps.learning.serializers import LearningPathSerializer


class CourseBuilderPathCreateView(APIView):
    permission_classes = [CanBuildCourse]

    def post(self, request):
        serializer = LearningPathCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        path = create_learning_path(serializer.validated_data)
        return Response(LearningPathSerializer(path).data, status=status.HTTP_201_CREATED)
