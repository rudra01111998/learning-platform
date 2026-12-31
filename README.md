# Learning Platform

A dynamic learning platform for Dushyant and other learners. One person can follow an AI path, another person can create a Node + React path. The aim is to learn, practise, get feedback, see weak areas and receive reminders in one place — on web and mobile.

> Status: Phase 3 — Week 1 and Week 2 core-Python lessons and exercises are seeded, on top of real accounts, persistent progress and an isolated Python code runner. Not deployed yet; not production-hardened.

## What is included now

- Angular frontend with feature modules and separate `.ts`, `.html` and `.css` files for components. Responsive for desktop/mobile; PWA-ready, Capacitor can wrap it later.
- Login/register always use the Django JWT APIs — there is **no demo-login fallback** and no frontend seed-data fallback. If the backend is down or credentials are wrong, the learner sees a clear error.
- Django + Django REST Framework backend with modular apps and clean layers: routes (`urls.py`), controllers/views, serializers, models, services, selectors, permissions and tests.
- Seed learning paths: Dushyant's 12-week AI path and a sample Node + React path (seed command is idempotent).
- **Week 1 content is ready to learn from today**: 8 database-seeded core-Python lessons (variables/types/input-output, conditions, loops, functions, strings, lists/tuples/sets, dictionaries, debugging syntax vs logic errors) with simple-English explanations, examples, common mistakes and small tasks, plus 18 practice exercises mapped to lessons/concepts with starter code, hints and visible + hidden tests. Lesson pages render formatted content with code blocks and link straight to their exercises; the dashboard's today's task opens Week 1 Day 1 for a new learner.
- **Isolated code runner** (`code-runner/`): a separate standard-library-only Python service. Django sends code + visible/hidden tests over HTTP; the runner executes in a child process with timeout, resource limits, minimal environment, temporary directory and truncated output, and returns syntax / logic / runtime / timeout / passed feedback with per-test results and hints. Learner code never runs inside Django.
- **Persistent per-user progress**: enrolments, lesson completion, submission history, rolling concept scores, weak areas, streak and today's task — all calculated from real database rows, not demo data.
- Docker Compose for PostgreSQL, Redis, Django backend, Angular frontend and the hardened code-runner container (internal-only network, read-only filesystem, dropped capabilities, CPU/memory/pid limits).

## Folder structure

```text
learning-platform/
  frontend/                 Angular app (web + mobile browser, PWA-ready)
    src/app/
      core/                 App-wide services, guards, interceptors, models
      shared/               Reusable components used by many features
      features/
        auth/               Login/register pages
        dashboard/          Today's task, streak, weak areas
        learning/           Learning paths, lessons, enrol + complete
        practice/           Exercises, code editor, feedback, attempt history
        progress/           Real progress and weak-area views
        reminders/          Reminder settings/list
        course-builder/     Create dynamic paths like Node + React
  backend/                  Django + DRF API
    config/settings/        Split settings: base, development, production
    apps/
      core/                 Shared models, health endpoint, permissions
      accounts/             Registration, JWT login, current user
      learning/             Paths, modules, lessons, concepts, seed command
      practice/             Exercises, submissions, runner HTTP client
      progress/             Enrolments, lesson completion, weak areas
      reminders/            Reminder settings
      course_builder/       Create dynamic paths
    Each app separates urls.py, views/ (controllers), serializers.py,
    models.py, services.py, selectors.py, permissions.py, admin.py and tests.
  code-runner/              Isolated sandbox service (Python stdlib only)
    runner/engine.py        Child-process execution with limits
    runner/harness.py       Runs inside the sandbox, calls the exercise function
    runner/server.py        HTTP API: GET /health, POST /run
    tests/                  Syntax/logic/runtime/timeout/passed tests
  docs/                     Product, architecture, data model, roadmap, security
  docker-compose.yml        Local services, including hardened code-runner
```

## Run locally

### Option A: Docker Compose (recommended)

```bash
cp .env.example .env
docker compose up --build
```

Then open:

- Frontend: http://localhost:4200
- Backend health: http://localhost:8000/health/

The code runner has no host port on purpose: only Django can reach it, over the internal Compose network.

### Option B: Run manually (three terminals)

Code runner:

```bash
cd code-runner
CODE_RUNNER_TOKEN=change-me-local-development-only python3 -m runner.server
```

Backend:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export CODE_RUNNER_URL=http://localhost:8001
export CODE_RUNNER_TOKEN=change-me-local-development-only
python manage.py migrate
python manage.py seed_learning_data
python manage.py runserver 8000
```

Frontend:

```bash
cd frontend
npm install
npm start
```

Open http://localhost:4200, register an account, enrol in the AI path, and start with the dashboard's today's task: **Week 1 Day 1: Variables, Types and Input/Output**. Read the lesson in the app, do its linked exercises (Greet the user, Age next year), mark the lesson complete, and continue lesson by lesson — no other websites needed for Weeks 1–2. Week 2 (Python core II: OOP, inheritance, dataclasses, modules/packages, exceptions, logging, type hints and clean function design, ending in a command-line tool project) follows the same pattern: 8 seeded lessons and 20 exercises, including trap-focused practice such as the shared mutable class attribute, forgetting `super().__init__()`, dataclass mutable defaults and swallowing exceptions.

> Manual runner note: locally the runner executes code in a restricted child process, but still as your OS user. That is a development-only isolation level. The Docker Compose setup is the production-shaped path; a public deployment needs a stronger sandbox (see `docs/code-runner-security.md`).

## Tests

```bash
cd backend && python manage.py check && python manage.py test
cd code-runner && python3 -m unittest discover -s tests -v
cd frontend && npm run build
```

## Important safety rule

The practice feature must not execute learner code inside the Django backend. Django only parses code with `compile()` for syntax feedback; real test execution happens in the isolated code-runner service. If the runner is unavailable, submissions are stored as `queued` and progress scores are not punished.

## Known limitations

- Python exercises only; JavaScript/TypeScript runner comes later.
- Auth still needs email verification, password reset, refresh-token rotation/blacklisting and rate limiting before public use.
- Course-builder writes are not yet restricted to builder/admin roles.
- Reminder delivery (push/email/calendar), PWA service worker/offline and Capacitor are later phases.
- Docker Compose is written and reviewed but could not be run in the build environment (Docker unavailable there).

## Next steps

See `docs/roadmap.md`.
