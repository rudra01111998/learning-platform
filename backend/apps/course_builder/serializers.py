"""Course-builder serializers."""
from rest_framework import serializers


class LearningPathCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=200)
    description = serializers.CharField(required=False, allow_blank=True, default="")
    level = serializers.CharField(required=False, default="beginner")
    estimated_weeks = serializers.IntegerField(required=False, default=12, min_value=1, max_value=104)
    module_titles = serializers.ListField(
        child=serializers.CharField(max_length=200), required=False, default=list
    )
