from django.urls import path

from apps.learning.views import LearningPathDetailView, LearningPathListView, LessonDetailView

urlpatterns = [
    path("", LearningPathListView.as_view(), name="learning-path-list"),
    path("<slug:slug>/", LearningPathDetailView.as_view(), name="learning-path-detail"),
    path("lessons/<int:lesson_id>/", LessonDetailView.as_view(), name="lesson-detail"),
]
