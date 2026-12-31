# Code Runner Security

## Rule

Never execute learner-submitted code inside the main Django backend process or container. Learner code is untrusted, even when the learner is friendly. A bug or malicious test can read secrets, delete files, mine crypto, attack the network or crash the API for everyone.

## What Phase 2 implements

- Django parses Python with `compile()` for syntax feedback. Parsing does not run code.
- Valid code + visible/hidden tests are sent over HTTP to the separate `code-runner/` service (`POST /run`, shared-token header). Django stores the structured result and updates progress.
- If the runner is unavailable, the submission is stored as `queued`; progress scores are not changed.
- The runner executes each submission in a fresh child process (`runner/harness.py`) with:
  - strict wall-clock timeout; the whole process group is killed;
  - temporary working directory, deleted afterwards;
  - minimal environment — backend secrets are never inherited;
  - stdout/stderr to size-capped files, returned truncated;
  - POSIX resource limits where available: CPU, 256 MiB address space, file size, open files, process count;
  - network blocked in the harness as a second layer;
  - hidden test inputs/expected/actual values never returned to the learner.
- Feedback kinds: `syntax`, `logic`, `runtime`, `timeout`, `passed`, `queued`, each with a learner-friendly message and hint.

## Isolation levels — read this before deploying

1. **Manual local run (development only).** `python -m runner.server` on a developer machine runs learner code in a restricted child process, but still as that OS user. A determined escape could read local files. Only use it with code you trust (your own learning).
2. **Docker Compose (production-shaped).** The runner container is non-root, read-only filesystem with a small tmpfs, all capabilities dropped, `no-new-privileges`, CPU/memory/pid limits, and it sits on an `internal: true` network with no internet and no host ports. Only Django can reach it. This is the minimum for any shared deployment.
3. **Public production (later phase).** Add a stronger boundary: one short-lived container/microVM per submission or gVisor/Firecracker, ideally a separate runner host, plus a submission queue, per-user rate limits, abuse detection, seccomp/AppArmor profiles and a penetration test.

## Feedback classification

- **Syntax:** parser error before execution. Show line number and simple explanation.
- **Runtime:** exception, crash or memory limit during execution.
- **Timeout:** wall-clock limit exceeded; usually an infinite loop.
- **Logic:** program finishes but one or more tests fail. Show expected vs actual for visible tests; hide hidden test details.
- **Passed:** all visible and hidden tests pass within limits.
- **Queued:** runner unavailable; attempt saved, no score change.

## Test-case format

- `input_data` is a Python literal for the single function argument, e.g. `[1, 2, 3]`, `'AI is AI'`, `{'user': {'name': 'A'}}`.
- `expected_output` is a Python literal (`6`, `{'ai': 2}`, `None`); non-literal text is treated as a plain string (`Dushyant`).
- The exercise function name comes from the first `def` in `starter_code`.

## Languages

Python first, because Dushyant's first month is core Python. Add JavaScript/TypeScript later for Node + React learners, using the same isolation rules and separate runner images.

## Production checklist

- Threat model and penetration test before public launch.
- Stronger sandbox boundary (see isolation level 3) and per-user rate limiting.
- Rotate `CODE_RUNNER_TOKEN` and keep it out of git; never reuse the local-development value.
- Dependency scanning and image updates.
- Audit logs without storing secrets or learner code beyond the retention policy.
- Abuse reporting and account suspension process.
