"""Sandbox execution engine.

``run_python`` executes learner code in a *separate child process* with:

- a strict wall-clock timeout (the whole process group is killed);
- a temporary working directory that is deleted afterwards;
- a minimal environment (no inherited secrets);
- stdout/stderr redirected to files with a size cap, then truncated;
- POSIX resource limits (CPU, memory, file size, open files) where available.

IMPORTANT: on a developer machine this is a *development-only* isolation
level. A local subprocess still runs as your OS user. The production path is
the hardened container in docker-compose.yml (internal-only network,
read-only filesystem, dropped capabilities, CPU/memory/pid limits), and a
public deployment should use a stronger sandbox (gVisor/Firecracker or a
dedicated runner host). See docs/code-runner-security.md.
"""

import json
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HARNESS_PATH = Path(__file__).with_name("harness.py")

MAX_CODE_CHARS = 50_000
MAX_TESTS = 50
DEFAULT_TIMEOUT_SECONDS = 2.0
MAX_TIMEOUT_SECONDS = 5.0
DEFAULT_MAX_OUTPUT_CHARS = 4_000

HINTS = {
    "syntax": "Check brackets, quotes, indentation and colons near the reported line.",
    "logic": "Trace one visible test by hand: write the value of each variable after every line, then compare with the expected output.",
    "runtime": "Read the error type first (for example KeyError or TypeError), then check the values on the reported line.",
    "timeout": "Your code probably has an infinite loop. Check that the loop condition changes on every iteration.",
    "passed": "Try to explain your solution aloud in two sentences — that is how it becomes permanent knowledge.",
    "queued": "The code runner is unavailable, so logic tests could not run yet. Try again shortly.",
}


def _resource_limits(timeout_seconds: float):
    """Return a preexec_fn applying POSIX rlimits, or None if unavailable."""
    try:
        import resource
    except ImportError:  # Non-POSIX platform: rely on timeout + container limits.
        return None

    cpu_seconds = max(1, int(timeout_seconds) + 1)

    def apply_limits() -> None:
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_seconds, cpu_seconds + 1))
        # 256 MiB address space is plenty for beginner exercises.
        resource.setrlimit(resource.RLIMIT_AS, (256 * 1024 * 1024, 256 * 1024 * 1024))
        # Cap any file the learner writes (including captured output).
        resource.setrlimit(resource.RLIMIT_FSIZE, (1024 * 1024, 1024 * 1024))
        resource.setrlimit(resource.RLIMIT_NOFILE, (64, 64))
        try:
            resource.setrlimit(resource.RLIMIT_NPROC, (64, 64))
        except (ValueError, OSError):
            pass  # Some container setups already restrict this.

    return apply_limits


def _read_truncated(path: Path, limit: int) -> str:
    try:
        data = path.read_bytes()[: limit + 1]
    except OSError:
        return ""
    text = data.decode("utf-8", errors="replace")
    if len(text) > limit:
        return text[:limit] + "\n…[output truncated]"
    return text


def _result(kind, message, *, line_number=None, test_results=None, stdout="", stderr="", duration_ms=0):
    test_results = test_results or []
    passed = sum(1 for item in test_results if item.get("status") == "passed")
    total = len(test_results)
    return {
        "status": "checked" if kind != "queued" else "queued_for_sandbox",
        "feedback_kind": kind,
        "score": round((passed / total) * 100, 1) if total else (100.0 if kind == "passed" else 0.0),
        "message": message,
        "line_number": line_number,
        "hint": HINTS.get(kind, ""),
        "passed_tests": passed,
        "total_tests": total,
        "test_results": test_results,
        "stdout": stdout,
        "stderr": stderr,
        "duration_ms": duration_ms,
    }


def run_python(code, tests, function_name=None, timeout_seconds=DEFAULT_TIMEOUT_SECONDS,
               max_output_chars=DEFAULT_MAX_OUTPUT_CHARS) -> dict:
    """Run learner Python code against test cases and return structured feedback."""
    if len(code) > MAX_CODE_CHARS:
        return _result("runtime", "Code is too long for one exercise submission.")
    tests = list(tests or [])[:MAX_TESTS]
    timeout = min(max(float(timeout_seconds or DEFAULT_TIMEOUT_SECONDS), 0.1), MAX_TIMEOUT_SECONDS)

    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="learner-run-") as tmp:
        tmp_path = Path(tmp)
        payload_path = tmp_path / "payload.json"
        result_path = tmp_path / "result.json"
        stdout_path = tmp_path / "stdout.txt"
        stderr_path = tmp_path / "stderr.txt"
        payload_path.write_text(
            json.dumps({"code": code, "tests": tests, "function_name": function_name}),
            encoding="utf-8",
        )

        # Minimal environment: never inherit backend secrets.
        env = {
            "PATH": "/usr/bin:/bin",
            "HOME": str(tmp_path),
            "TMPDIR": str(tmp_path),
            "LANG": "C.UTF-8",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONNOUSERSITE": "1",
        }

        with open(stdout_path, "wb") as stdout_file, open(stderr_path, "wb") as stderr_file:
            process = subprocess.Popen(
                [sys.executable, "-I", "-s", str(HARNESS_PATH), str(payload_path), str(result_path)],
                cwd=tmp,
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=stdout_file,
                stderr=stderr_file,
                start_new_session=True,  # Own process group so timeout kills children too.
                preexec_fn=_resource_limits(timeout),
            )
            try:
                process.wait(timeout=timeout)
                timed_out = False
            except subprocess.TimeoutExpired:
                timed_out = True
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except (ProcessLookupError, PermissionError):
                    process.kill()
                process.wait()

        duration_ms = int((time.monotonic() - started) * 1000)
        stdout = _read_truncated(stdout_path, max_output_chars)
        stderr = _read_truncated(stderr_path, max_output_chars)

        if timed_out:
            return _result(
                "timeout",
                f"Your code took longer than {timeout:g} seconds and was stopped.",
                stdout=stdout, stderr=stderr, duration_ms=duration_ms,
            )

        if result_path.exists():
            try:
                harness_result = json.loads(result_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                harness_result = None
            if harness_result:
                return _result(
                    harness_result.get("feedback_kind", "runtime"),
                    harness_result.get("message", ""),
                    line_number=harness_result.get("line_number"),
                    test_results=harness_result.get("test_results", []),
                    stdout=stdout, stderr=stderr, duration_ms=duration_ms,
                )

        # Harness died before writing a result (crash, memory limit, os._exit…).
        detail = stderr.strip().splitlines()[-1] if stderr.strip() else "the runner process stopped unexpectedly"
        return _result(
            "runtime",
            f"Your code stopped the runner: {detail}",
            stdout=stdout, stderr=stderr, duration_ms=duration_ms,
        )
