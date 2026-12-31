from django.urls import path

from apps.course_builder.views import CourseBuilderPathCreateView

urlpatterns = [path("paths/", CourseBuilderPathCreateView.as_view(), name="course-builder-path-create")]
