"""Course-builder business logic."""
from django.utils.text import slugify

from apps.learning.models import LearningPath, Lesson, Module


def create_learning_path(data: dict) -> LearningPath:
    """Create a dynamic path, for example Node + React, from builder input."""
    base_slug = slugify(data["title"]) or "learning-path"
    slug = base_slug
    counter = 2
    while LearningPath.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1

    path = LearningPath.objects.create(
        slug=slug,
        title=data["title"],
        description=data.get("description", ""),
        level=data.get("level", "beginner"),
        estimated_weeks=data.get("estimated_weeks", 12),
        is_published=True,
    )
    for index, title in enumerate(data.get("module_titles") or ["Module 1"], start=1):
        module = Module.objects.create(
            path=path,
            title=title,
            description="Created from course builder. Add lessons and exercises next.",
            week_number=index,
            sort_order=index,
        )
        Lesson.objects.create(
            module=module,
            title=f"Start here: {title}",
            summary="Add lesson content from the course builder.",
            content_markdown=f"# {title}\n\nAdd explanation, examples and practice here.",
            sort_order=1,
        )
    return path
