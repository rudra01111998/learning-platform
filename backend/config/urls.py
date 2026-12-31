"""Root URL routes. Each app owns its own urls.py."""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", include("apps.core.urls")),
    path("api/auth/", include("apps.accounts.urls")),
    path("api/learning-paths/", include("apps.learning.urls")),
    path("api/practice/", include("apps.practice.urls")),
    path("api/progress/", include("apps.progress.urls")),
    path("api/reminders/", include("apps.reminders.urls")),
    path("api/course-builder/", include("apps.course_builder.urls")),
]
