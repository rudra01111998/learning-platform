"""Practice read queries."""

from apps.practice.models import Exercise, Submission


def exercises():
    return Exercise.objects.select_related("lesson").prefetch_related("concepts", "test_cases").order_by("lesson__module__week_number", "lesson__sort_order", "id")


def exercise_by_id(exercise_id: int):
    return exercises().filter(id=exercise_id).first()


def submissions_for_user(user, exercise_id=None):
    queryset = Submission.objects.filter(user=user).select_related("exercise")
    if exercise_id:
        queryset = queryset.filter(exercise_id=exercise_id)
    return queryset


def submission_for_user(user, submission_id: int):
    return submissions_for_user(user).filter(id=submission_id).first()
