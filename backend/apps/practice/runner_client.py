"""HTTP client for the isolated code-runner service.

Django must never execute learner code. This client sends the code and the
exercise test cases to the separate runner service (see ../../code-runner/)
and returns its structured feedback. Any connection problem raises
``RunnerUnavailable`` so the caller can store a graceful ``queued``
submission instead of failing the request.
"""

import ast
import json
import urllib.error
import urllib.request

from django.conf import settings


class RunnerUnavailable(Exception):
    """The code-runner service could not be reached or returned bad data."""


def run_code_via_runner(code: str, exercise) -> dict:
    base_url = (getattr(settings, "CODE_RUNNER_URL", "") or "").rstrip("/")
    if not base_url:
        raise RunnerUnavailable("CODE_RUNNER_URL is not configured.")

    payload = {
        "language": exercise.language or "python",
        "code": code,
        "function_name": _function_name_from_starter(exercise.starter_code),
        "timeout_seconds": getattr(settings, "CODE_RUNNER_TIMEOUT_SECONDS", 2),
        "tests": [
            {
                "input_data": test.input_data,
                "expected_output": test.expected_output,
                "is_hidden": test.is_hidden,
                "explanation": test.explanation,
            }
            for test in exercise.test_cases.all().order_by("id")
        ],
    }
    request = urllib.request.Request(
        f"{base_url}/run",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "X-Runner-Token": getattr(settings, "CODE_RUNNER_TOKEN", "") or "",
        },
        method="POST",
    )
    # HTTP timeout must exceed the runner's own execution timeout.
    http_timeout = float(getattr(settings, "CODE_RUNNER_TIMEOUT_SECONDS", 2)) + 5
    try:
        with urllib.request.urlopen(request, timeout=http_timeout) as response:
            result = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RunnerUnavailable(str(error)) from error
    if not isinstance(result, dict) or "feedback_kind" not in result:
        raise RunnerUnavailable("Code runner returned an unexpected response.")
    return result


def _function_name_from_starter(starter_code: str):
    """Last top-level ``def`` in the starter code names the exercise function.

    Week 2 starters define classes first (with ``__init__`` and other
    methods) and the exercise function last, matching the runner
    harness's own detection. Taking the first ``def`` would mistake a
    method for the exercise function.
    """
    try:
        tree = ast.parse(starter_code or "")
    except SyntaxError:
        return None
    names = [
        node.name for node in tree.body if isinstance(node, ast.FunctionDef)
    ]
    return names[-1] if names else None
