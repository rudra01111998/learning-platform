from django.urls import path

from apps.practice.views import (
    ExerciseDetailView,
    ExerciseListView,
    SubmissionDetailView,
    SubmissionListCreateView,
)

urlpatterns = [
    path("exercises/", ExerciseListView.as_view(), name="exercise-list"),
    path("exercises/<int:exercise_id>/", ExerciseDetailView.as_view(), name="exercise-detail"),
    path("submissions/", SubmissionListCreateView.as_view(), name="submission-list-create"),
    path("submissions/<int:submission_id>/", SubmissionDetailView.as_view(), name="submission-detail"),
]
