# Code Runner Service

Isolated sandbox service that executes learner Python code against exercise test cases. Django never runs learner code; it calls this service over HTTP.

Standard library only — no pip installs, small and easy to audit.

## Files

- `runner/engine.py` — child-process execution with timeout, resource limits, minimal environment, temporary directory and truncated output.
- `runner/harness.py` — runs inside the sandbox boundary; loads learner code, calls the exercise function per test, writes structured JSON results. Hidden test details are redacted.
- `runner/server.py` — HTTP API: `GET /health`, `POST /run`.
- `tests/test_engine.py` — syntax, logic, runtime, timeout, passing, network-block and output-truncation tests.
- `Dockerfile` — non-root image; Compose adds network/filesystem/capability limits.

## Run locally (development only)

```bash
cd code-runner
CODE_RUNNER_TOKEN=change-me-local-development-only python3 -m runner.server
# Listening on 0.0.0.0:8001
```

Then start Django with `CODE_RUNNER_URL=http://localhost:8001` and the same token.

> Local subprocess execution still runs as your OS user. It is for your own learning code during development. Use the Docker Compose setup for anything shared, and see `../docs/code-runner-security.md` before any public deployment.

## API

`POST /run` with header `X-Runner-Token: <token>` (required when `CODE_RUNNER_TOKEN` is set):

```json
{
  "language": "python",
  "code": "def sum_numbers(numbers):\n    return sum(numbers)\n",
  "function_name": "sum_numbers",
  "timeout_seconds": 2,
  "tests": [
    {"input_data": "[1, 2, 3]", "expected_output": "6", "is_hidden": false, "explanation": "1+2+3"}
  ]
}
```

Response: `status`, `feedback_kind` (`syntax|logic|runtime|timeout|passed`), `score`, `message`, `line_number`, `hint`, `passed_tests`, `total_tests`, per-test `test_results`, truncated `stdout`/`stderr`, `duration_ms`.

Test format: `input_data` is a Python literal for the single function argument; `expected_output` is a Python literal, or plain text treated as a string.

## Tests

```bash
python3 -m unittest discover -s tests -v
```
