"""Progress business logic: enrolments, lesson completion, weak areas.

Phase 2: every number here comes from real database rows for the signed-in
learner — enrolments, lesson completions and exercise submissions. There is
no demo data.

Weak-area rule (simple and explainable):
- each submission updates the rolling score of every concept the exercise
  tests: first attempt sets the score, later attempts move it 40% of the
  way toward the new submission score, so recent work matters most;
- repeated error kinds (syntax/logic/runtime/timeout) are remembered;
- a concept is ``weak`` below 60, ``improving`` at 60-79, ``strong`` at 80+,
  and ``not_started`` until the first attempt.
"""

from datetime import timedelta

from django.utils import timezone

from apps.progress.models import ConceptProgress, Enrolment, LessonCompletion
from apps.progress.selectors import (
    completed_lesson_ids,
    concept_progress_map,
    concepts_in_path,
    enrolment_for,
    lessons_in_path,
    path_by_slug,
)

DEFAULT_PATH_SLUG = "ai-foundations-12-weeks"


def concept_status(score: float, attempts: int) -> str:
    if attempts == 0:
        return "not_started"
    if score >= 80:
        return "strong"
    if score >= 60:
        return "improving"
    return "weak"


def suggestion_for(status: str, title: str) -> str:
    if status == "strong":
        return f"Revise {title} once a week and move to harder problems."
    if status == "improving":
        return f"Practise two more {title} exercises and explain your code aloud."
    if status == "weak":
        return f"Re-read the {title} lesson, then solve easy exercises slowly without copying."
    return f"Start {title} with the lesson and one easy exercise."


def summarise_attempts(attempts: list[dict]) -> list[dict]:
    """Pure helper kept for unit tests of the scoring rule."""
    concepts = []
    for item in attempts:
        scores = item.get("scores", [])
        average = round(sum(scores) / len(scores), 1) if scores else 0.0
        error_penalty = min(15, len(item.get("errors", [])) * 5)
        effective_score = max(0.0, average - error_penalty) if scores else 0.0
        status = concept_status(effective_score, item.get("attempts", 0))
        concepts.append({
            "concept_key": item["concept_key"],
            "title": item["title"],
            "score": effective_score,
            "attempts": item.get("attempts", 0),
            "status": status,
            "suggestion": suggestion_for(status, item["title"]),
        })
    return concepts


def enrol_user(user, path) -> Enrolment:
    enrolment, _ = Enrolment.objects.get_or_create(user=user, path=path)
    return enrolment


def _touch_enrolment(user, path) -> Enrolment:
    enrolment = enrol_user(user, path)
    enrolment.last_activity_at = timezone.now()
    enrolment.save(update_fields=["last_activity_at", "updated_at"])
    return enrolment


def complete_lesson(user, lesson) -> LessonCompletion:
    """Mark a lesson complete (idempotent) and enrol the learner if needed."""
    completion, _ = LessonCompletion.objects.get_or_create(user=user, lesson=lesson)
    path = lesson.module.path
    enrolment = _touch_enrolment(user, path)
    total = lessons_in_path(path).count()
    if total and len(completed_lesson_ids(user, path)) >= total:
        enrolment.status = Enrolment.Status.COMPLETED
        enrolment.completed_at = timezone.now()
        enrolment.save(update_fields=["status", "completed_at", "updated_at"])
    return completion


def record_submission(submission) -> None:
    """Update concept progress from one real exercise submission.

    Called by the practice app after a submission is stored. Queued
    submissions (runner unavailable) do not change scores — the learner
    should not be punished for our infrastructure being down.
    """
    if submission.feedback_kind == "queued":
        return
    exercise = submission.exercise
    path = None
    if exercise.lesson_id:
        path = exercise.lesson.module.path
    if path is None:
        enrolment = submission.user.enrolments.order_by("-started_at").first()
        path = enrolment.path if enrolment else path_by_slug(DEFAULT_PATH_SLUG)
    if path is None:
        return

    _touch_enrolment(submission.user, path)
    now = timezone.now()
    for concept in exercise.concepts.all():
        record, _ = ConceptProgress.objects.get_or_create(
            user=submission.user, path=path, concept=concept
        )
        if record.attempts == 0:
            record.score = float(submission.score)
        else:
            record.score = round(record.score * 0.6 + float(submission.score) * 0.4, 1)
        record.best_score = max(record.best_score, float(submission.score))
        record.last_score = float(submission.score)
        record.attempts += 1
        record.last_attempt_at = now
        if submission.feedback_kind != "passed":
            record.error_kinds = (list(record.error_kinds) + [submission.feedback_kind])[-10:]
        if submission.feedback_kind == "passed" and record.score >= 80 and not record.completed_at:
            record.completed_at = now
        record.save()


def _current_streak_days(user) -> int:
    """Consecutive active days (submission or lesson completion) up to today."""
    from apps.practice.models import Submission

    active_dates = set()
    for created_at in Submission.objects.filter(user=user).values_list("created_at", flat=True):
        active_dates.add(timezone.localtime(created_at).date())
    for completed_at in LessonCompletion.objects.filter(user=user).values_list("completed_at", flat=True):
        active_dates.add(timezone.localtime(completed_at).date())
    if not active_dates:
        return 0
    today = timezone.localdate()
    # A streak still counts if the learner was active yesterday, not yet today.
    cursor = today if today in active_dates else today - timedelta(days=1)
    streak = 0
    while cursor in active_dates:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def progress_summary(user, path_slug: str = DEFAULT_PATH_SLUG) -> dict | None:
    """Real per-user summary. Returns None when the path does not exist."""
    path = path_by_slug(path_slug)
    if path is None:
        return None

    lessons = list(lessons_in_path(path))
    done_ids = completed_lesson_ids(user, path)
    completion = round((len(done_ids) / len(lessons)) * 100, 1) if lessons else 0.0

    progress_map = concept_progress_map(user, path)
    concepts = []
    for concept in concepts_in_path(path):
        record = progress_map.get(concept.id)
        score = round(record.score, 1) if record else 0.0
        attempts = record.attempts if record else 0
        status = concept_status(score, attempts)
        concepts.append({
            "concept_key": concept.key,
            "title": concept.title,
            "score": score,
            "attempts": attempts,
            "status": status,
            "suggestion": suggestion_for(status, concept.title),
        })
    weak = sorted(
        [c for c in concepts if c["status"] in {"weak", "not_started"}],
        key=lambda c: (c["score"], c["concept_key"]),
    )

    from apps.practice.models import Submission

    submissions = Submission.objects.filter(user=user, exercise__lesson__module__path=path)
    next_lesson = next((lesson for lesson in lessons if lesson.id not in done_ids), None)
    if next_lesson is not None:
        # Lesson titles may already start with "Week N …"; avoid "Week 1: Week 1 …".
        prefix = "" if next_lesson.title.lower().startswith("week ") else f"Week {next_lesson.module.week_number}: "
        today_task = (
            f"{prefix}{next_lesson.title} — "
            "read the lesson in the app, then complete its practice exercises."
        )
    elif weak:
        today_task = f"Revise your weakest area: {weak[0]['title']}. {weak[0]['suggestion']}"
    else:
        today_task = "Path complete. Revise weak areas and build your portfolio project."

    return {
        "path_slug": path.slug,
        "enrolled": enrolment_for(user, path) is not None,
        "completion_percent": completion,
        "completed_lessons": len(done_ids),
        "total_lessons": len(lessons),
        "total_submissions": submissions.count(),
        "passed_submissions": submissions.filter(feedback_kind="passed").count(),
        "current_streak_days": _current_streak_days(user),
        "today_task": today_task,
        "today_lesson_id": next_lesson.id if next_lesson is not None else None,
        "today_lesson_title": next_lesson.title if next_lesson is not None else "",
        "concepts": concepts,
        "weak_areas": weak,
    }
