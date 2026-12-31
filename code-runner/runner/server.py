"""HTTP server for the code-runner service (standard library only).

Endpoints:
- ``GET  /health`` -> ``{"status": "ok", "service": "code-runner"}``
- ``POST /run``    -> run Python code against test cases.

Request body for /run::

    {
      "language": "python",
      "code": "def sum_numbers(numbers): ...",
      "function_name": "sum_numbers",          // optional
      "timeout_seconds": 2,                    // optional, clamped by engine
      "tests": [
        {"input_data": "[1, 2, 3]", "expected_output": "6",
         "is_hidden": false, "explanation": "1 + 2 + 3 = 6"}
      ]
    }

If the ``CODE_RUNNER_TOKEN`` environment variable is set, callers must send
it in the ``X-Runner-Token`` header. Django does this automatically.
Run locally with: ``python -m runner.server`` (from the code-runner folder).
"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from runner.engine import MAX_CODE_CHARS, MAX_TESTS, run_python

MAX_BODY_BYTES = 256 * 1024


class RunnerHandler(BaseHTTPRequestHandler):
    server_version = "LearningPlatformCodeRunner/1.0"

    def log_message(self, format, *args):  # Keep logs quiet; never log learner code.
        pass

    def _send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _authorised(self) -> bool:
        expected = os.getenv("CODE_RUNNER_TOKEN", "")
        return not expected or self.headers.get("X-Runner-Token", "") == expected

    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"status": "ok", "service": "code-runner"})
        else:
            self._send_json(404, {"detail": "Not found."})

    def do_POST(self):
        if self.path != "/run":
            self._send_json(404, {"detail": "Not found."})
            return
        if not self._authorised():
            self._send_json(401, {"detail": "Invalid runner token."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > MAX_BODY_BYTES:
            self._send_json(400, {"detail": "Request body missing or too large."})
            return
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(400, {"detail": "Request body must be JSON."})
            return

        language = str(payload.get("language", "python")).lower()
        if language != "python":
            self._send_json(400, {"detail": f"Language '{language}' is not supported yet. Python only for now."})
            return
        code = payload.get("code", "")
        tests = payload.get("tests", [])
        if not isinstance(code, str) or len(code) > MAX_CODE_CHARS:
            self._send_json(400, {"detail": "Code missing or too long."})
            return
        if not isinstance(tests, list) or len(tests) > MAX_TESTS:
            self._send_json(400, {"detail": "Tests must be a list of at most 50 items."})
            return

        result = run_python(
            code,
            tests,
            function_name=payload.get("function_name") or None,
            timeout_seconds=payload.get("timeout_seconds", 2),
        )
        self._send_json(200, result)


def main() -> None:
    host = os.getenv("CODE_RUNNER_HOST", "0.0.0.0")
    port = int(os.getenv("CODE_RUNNER_PORT", "8001"))
    server = ThreadingHTTPServer((host, port), RunnerHandler)
    print(f"Code runner listening on {host}:{port}", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
