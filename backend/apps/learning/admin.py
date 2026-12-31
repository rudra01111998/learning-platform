from django.contrib import admin

from apps.learning.models import Concept, LearningPath, Lesson, Module

admin.site.register([Concept, LearningPath, Module, Lesson])
