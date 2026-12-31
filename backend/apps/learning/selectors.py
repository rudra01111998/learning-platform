"""Learning read queries, kept separate from views."""
from apps.learning.models import LearningPath, Lesson


def published_paths():
    return (
        LearningPath.objects.filter(is_published=True)
        .prefetch_related("modules__lessons__concepts")
        .order_by("id")
    )


def path_by_slug(slug: str):
    return published_paths().filter(slug=slug).first()


def lesson_by_id(lesson_id: int):
    return Lesson.objects.prefetch_related("concepts").filter(id=lesson_id).first()
