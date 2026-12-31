"""Test harness executed in a child process by engine.py.

This file runs *inside* the sandbox boundary. It loads the learner's code,
calls the exercise function once per test case and writes a JSON result file.

It is deliberately dependency-free (Python standard library only) so the
runner image stays small and easy to audit.

Test-case format (shared with Django's ExerciseTestCase model):
- ``input_data``: a Python literal for the single function argument,
  e.g. ``"[1, 2, 3]"``, ``"'AI is AI'"`` or ``"{'user': {'name': 'A'}}"``.
- ``expected_output``: a Python literal, e.g. ``"6"`` or ``"{'ai': 2}"``.
  If it is not a valid literal it is treated as a plain string, so
  ``"Dushyant"`` means the string ``Dushyant``.
"""

import ast
import json
import math
import socket
import sys
import traceback

LEARNER_FILENAME = "<learner-submission>"
MAX_REPR_CHARS = 500


def block_network() -> None:
    """Best-effort network block for the local development runner.

    The real network guarantee comes from the container network setup in
    docker-compose.yml (the runner sits on an internal-only network).
    This monkey-patch is a second layer for local subprocess runs.
    """

    def _blocked(*args, **kwargs):
        raise OSError("Network access is disabled in the code runner.")

    socket.socket = _blocked  # type: ignore[assignment]
    socket.create_connection = _blocked  # type: ignore[assignment]


def parse_literal(text):
    """Parse a test input/expected value; fall back to the raw string."""
    if not isinstance(text, str):
        return text
    try:
        return ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return text


def values_match(actual, expected) -> bool:
    if isinstance(actual, float) or isinstance(expected, float):
        try:
            return math.isclose(float(actual), float(expected), rel_tol=1e-9, abs_tol=1e-9)
        except (TypeError, ValueError):
            return False
    return actual == expected


def short_repr(value) -> str:
    text = repr(value)
    return text if len(text) <= MAX_REPR_CHARS else text[:MAX_REPR_CHARS] + "…"


def learner_line_number(error: BaseException):
    """Line number in the learner's code where an error happened, if known."""
    for frame in reversed(traceback.extract_tb(error.__traceback__)):
        if frame.filename == LEARNER_FILENAME:
            return frame.lineno
    return None


def detect_function_name(code: str):
    """Last top-level function defined in the code (the exercise function)."""
    tree = ast.parse(code)
    names = [node.name for node in tree.body if isinstance(node, ast.FunctionDef)]
    return names[-1] if names else None


def run(payload: dict) -> dict:
    code = payload["code"]
    tests = payload.get("tests", [])
    function_name = payload.get("function_name")

    # 1. Syntax check: compile() parses but does not execute.
    try:
        compiled = compile(code, LEARNER_FILENAME, "exec")
    except SyntaxError as error:
        return {
            "feedback_kind": "syntax",
            "message": f"Syntax error: {error.msg}",
            "line_number": error.lineno,
            "test_results": [],
        }

    if not function_name:
        function_name = detect_function_name(code)
    if not function_name:
        return {
            "feedback_kind": "runtime",
            "message": "No function definition found. Define the function from the exercise prompt.",
            "line_number": None,
            "test_results": [],
        }

    # 2. Execute the learner's top-level code in a fresh namespace.
    block_network()
    namespace: dict = {"__name__": "__learner__", "__builtins__": __builtins__}
    try:
        exec(compiled, namespace)
    except BaseException as error:  # noqa: BLE001 - report any learner error
        return {
            "feedback_kind": "runtime",
            "message": f"Your code raised {type(error).__name__}: {error}",
            "line_number": learner_line_number(error),
            "test_results": [],
        }

    function = namespace.get(function_name)
    if not callable(function):
        return {
            "feedback_kind": "runtime",
            "message": f"Function `{function_name}` was not found. Check the function name in the prompt.",
            "line_number": None,
            "test_results": [],
        }

    # 3. Run each test case and record a per-test result.
    results = []
    saw_runtime_error = False
    first_runtime_line = None
    for index, test in enumerate(tests):
        hidden = bool(test.get("is_hidden"))
        entry = {"index": index, "is_hidden": hidden, "status": "failed"}
        if not hidden:
            entry["input_data"] = test.get("input_data", "")
            entry["expected_output"] = test.get("expected_output", "")
            entry["explanation"] = test.get("explanation", "")
        try:
            argument = parse_literal(test.get("input_data", ""))
            expected = parse_literal(test.get("expected_output", ""))
            actual = function(argument)
        except BaseException as error:  # noqa: BLE001
            saw_runtime_error = True
            if first_runtime_line is None:
                first_runtime_line = learner_line_number(error)
            entry["status"] = "error"
            entry["error"] = f"{type(error).__name__}: {error}"
            results.append(entry)
            continue
        if not hidden:
            entry["actual_output"] = short_repr(actual)
        entry["status"] = "passed" if values_match(actual, expected) else "failed"
        results.append(entry)

    passed = sum(1 for item in results if item["status"] == "passed")
    if tests and passed == len(tests):
        kind, message = "passed", "All test cases passed. Well done!"
    elif saw_runtime_error:
        kind = "runtime"
        message = "Your code raised an error while running. Read the per-test error and fix that case first."
    else:
        kind = "logic"
        message = "Your code ran, but some test cases gave the wrong answer. Compare expected vs actual for the visible tests."

    return {
        "feedback_kind": kind,
        "message": message,
        "line_number": first_runtime_line,
        "test_results": results,
    }


def main() -> int:
    payload_path, result_path = sys.argv[1], sys.argv[2]
    with open(payload_path, encoding="utf-8") as handle:
        payload = json.load(handle)
    result = run(payload)
    with open(result_path, "w", encoding="utf-8") as handle:
        json.dump(result, handle)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
