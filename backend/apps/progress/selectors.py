"""Progress read queries, kept separate from views and services."""

from apps.learning.models import Concept, LearningPath, Lesson
from apps.progress.models import ConceptProgress, Enrolment, LessonCompletion


def path_by_slug(slug: str):
    return LearningPath.objects.filter(slug=slug, is_published=True).first()


def enrolments_for_user(user):
    return Enrolment.objects.filter(user=user).select_related("path")


def enrolment_for(user, path):
    return Enrolment.objects.filter(user=user, path=path).first()


def lessons_in_path(path):
    return Lesson.objects.filter(module__path=path).select_related("module").order_by(
        "module__sort_order", "module__week_number", "sort_order", "id"
    )


def completed_lesson_ids(user, path) -> set:
    return set(
        LessonCompletion.objects.filter(user=user, lesson__module__path=path).values_list(
            "lesson_id", flat=True
        )
    )


def concepts_in_path(path):
    """Concepts taught by the path's lessons or tested by their exercises."""
    from apps.practice.models import Exercise

    lesson_concept_ids = Concept.objects.filter(lessons__module__path=path).values_list("id", flat=True)
    exercise_concept_ids = Concept.objects.filter(
        exercises__in=Exercise.objects.filter(lesson__module__path=path)
    ).values_list("id", flat=True)
    return Concept.objects.filter(id__in=set(lesson_concept_ids) | set(exercise_concept_ids)).order_by("key")


def concept_progress_map(user, path) -> dict:
    return {
        record.concept_id: record
        for record in ConceptProgress.objects.filter(user=user, path=path).select_related("concept")
    }
