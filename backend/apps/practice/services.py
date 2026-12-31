"""Practice submission service.

Flow:
1. Parse the code with ``compile()`` in Django. Parsing only finds syntax
   errors; it never executes learner code.
2. Send valid code + test cases to the isolated code-runner service over
   HTTP (see runner_client.py and docs/code-runner-security.md).
3. Persist the full structured result and update concept progress.
4. If the runner is unavailable, store a graceful ``queued`` submission so
   the learner's attempt is not lost and progress is not punished.
"""

from apps.practice.models import Submission
from apps.practice.runner_client import RunnerUnavailable, run_code_via_runner
from apps.progress.services import record_submission

VALID_FEEDBACK_KINDS = {choice.value for choice in Submission.FeedbackKind}


def create_submission(user, exercise, code: str) -> Submission:
    try:
        compile(code, "<learner-submission>", "exec")
    except SyntaxError as error:
        submission = Submission.objects.create(
            user=user,
            exercise=exercise,
            code=code,
            status="checked",
            feedback_kind=Submission.FeedbackKind.SYNTAX,
            score=0,
            message=f"Syntax error: {error.msg}",
            line_number=error.lineno,
            hint="Check brackets, quotes, indentation and colons near the reported line.",
            passed_tests=0,
            total_tests=exercise.test_cases.count(),
        )
        record_submission(submission)
        return submission

    try:
        result = run_code_via_runner(code, exercise)
    except RunnerUnavailable:
        return Submission.objects.create(
            user=user,
            exercise=exercise,
            code=code,
            status="queued_for_sandbox",
            feedback_kind=Submission.FeedbackKind.QUEUED,
            score=0,
            message=(
                "Syntax looks valid, but the isolated code runner is unavailable "
                "right now, so logic tests are queued. Your attempt is saved; "
                "submit again when the runner is back."
            ),
            hint="Before submitting again, test your logic mentally with the visible examples.",
            passed_tests=0,
            total_tests=exercise.test_cases.count(),
        )

    feedback_kind = result.get("feedback_kind", "runtime")
    if feedback_kind not in VALID_FEEDBACK_KINDS:
        feedback_kind = "runtime"
    submission = Submission.objects.create(
        user=user,
        exercise=exercise,
        code=code,
        status=result.get("status", "checked"),
        feedback_kind=feedback_kind,
        score=float(result.get("score", 0) or 0),
        message=str(result.get("message", ""))[:2000],
        line_number=result.get("line_number"),
        hint=str(result.get("hint", ""))[:2000],
        passed_tests=int(result.get("passed_tests", 0) or 0),
        total_tests=int(result.get("total_tests", 0) or 0),
        test_results=result.get("test_results", []) or [],
        stdout=str(result.get("stdout", ""))[:4000],
        stderr=str(result.get("stderr", ""))[:4000],
        duration_ms=int(result.get("duration_ms", 0) or 0),
    )
    record_submission(submission)
    return submission
