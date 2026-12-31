# Architecture

## Simple picture

```text
Mobile browser / Desktop browser
            |
            v
Angular frontend  ---- HTTPS/JSON ---->  Django + DRF backend
  - feature modules                      - urls.py routes
  - services                             - views/ controllers
  - guards/interceptors                  - serializers, services, selectors
                                         - PostgreSQL
                                         - Redis (later: queues/cache)
                                                    |
                                                    v
                                         Isolated code-runner service
                                         (code-runner/, internal network only)
```

## Frontend: Angular

Angular is organised by feature so Dushyant can understand the code:

- `core/`: things used by the whole app, such as API service, auth service, guard and interceptor.
- `shared/`: reusable UI components, such as page header and progress bar.
- `features/auth`: login/register.
- `features/dashboard`: today's task, streak and weak areas.
- `features/learning`: path list, modules and lesson page.
- `features/practice`: exercise list and code editor.
- `features/progress`: charts/bars and weak areas.
- `features/reminders`: reminder list/form.
- `features/course-builder`: create dynamic paths.

Each component has separate files:

```text
login.component.ts    logic
login.component.html  template
login.component.css   styles
```

Routing is separated per feature. Services call the backend. Models describe TypeScript data shapes.

## Backend: Django + Django REST Framework

Dushyant chose Django for a properly structured backend framework. The backend is split into modular Django apps:

- `core`: shared timestamp model, health endpoint and shared permissions.
- `accounts`: registration, JWT login and current user.
- `learning`: learning paths, modules, lessons, concepts and the seed management command.
- `practice`: exercises, test cases, submissions, syntax parsing and the HTTP client for the code runner.
- `progress`: enrolments, lesson completion, concept progress and weak-area calculation from real submissions.
- `reminders`: learner reminder settings.
- `course_builder`: creating dynamic paths such as Node + React.

Each app separates concerns:

- `urls.py`: routes.
- `views/`: controllers/API views. Keep them thin.
- `serializers.py`: request/response validation and API shapes.
- `models.py`: Django ORM database models.
- `services.py`: business rules, such as weak-area calculation and feedback classification.
- `selectors.py`: read queries/repositories.
- `permissions.py`: app-specific access rules.
- `admin.py`: Django admin registration.
- `tests/`: app tests.

Settings are split into `config/settings/base.py`, `development.py` and `production.py`. Secrets come from environment variables. This separation makes testing easier: services can be unit-tested without HTTP, and views stay small.

## Database and cache

- PostgreSQL stores users, paths, modules, lessons, exercises, submissions, progress and reminders.
- Redis is included in Docker Compose for later queues, caching and rate limiting. Core screens do not depend on Redis yet.

## Code runner

Learner code is untrusted. Phase 2 implements `code-runner/`: a separate standard-library-only Python service. Django sends code + visible/hidden tests over HTTP (shared-token header) and receives structured syntax/logic/runtime/timeout/passed feedback. The runner executes each submission in a child process with timeout, resource limits, minimal environment and truncated output; in Docker Compose it is a hardened container on an internal-only network. If the runner is unavailable, Django stores a `queued` submission and does not change progress scores. See `code-runner-security.md` for isolation levels and production requirements.

## Mobile plan

1. Responsive web app.
2. PWA manifest and service worker for installable mobile experience.
3. Capacitor wrapper if native Android/iOS distribution is needed. The same Angular code is reused.

## Environments

- Local: Docker Compose or manual backend/frontend commands.
- Later: staging and production with managed PostgreSQL, HTTPS, secrets manager, backups and monitoring.
