"""Core API controllers/views."""
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.core.serializers import HealthSerializer
from apps.core.services import health_status


class HealthView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response(HealthSerializer(health_status()).data)
