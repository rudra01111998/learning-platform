from django.urls import path

from apps.progress.views import EnrolmentListCreateView, LessonCompleteView, ProgressSummaryView

urlpatterns = [
    path("summary/", ProgressSummaryView.as_view(), name="progress-summary"),
    path("enrolments/", EnrolmentListCreateView.as_view(), name="enrolment-list-create"),
    path("lessons/<int:lesson_id>/complete/", LessonCompleteView.as_view(), name="lesson-complete"),
]
