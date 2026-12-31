from django.contrib import admin

from apps.progress.models import ConceptProgress, Enrolment, LessonCompletion

admin.site.register([ConceptProgress, Enrolment, LessonCompletion])
