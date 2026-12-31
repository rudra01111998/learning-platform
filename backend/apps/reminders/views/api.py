"""Reminder controllers/views."""
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.reminders.selectors import reminders_for_user
from apps.reminders.serializers import ReminderSerializer


class ReminderListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(ReminderSerializer(reminders_for_user(request.user), many=True).data)

    def post(self, request):
        serializer = ReminderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        reminder = serializer.save(user=request.user)
        return Response(ReminderSerializer(reminder).data, status=status.HTTP_201_CREATED)
