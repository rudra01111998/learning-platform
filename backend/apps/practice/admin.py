from django.contrib import admin

from apps.practice.models import Exercise, ExerciseTestCase, Submission

admin.site.register([Exercise, ExerciseTestCase, Submission])
