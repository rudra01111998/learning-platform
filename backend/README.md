# Backend — Django + Django REST Framework

Properly structured Django backend with modular apps. Each app separates routes (`urls.py`), controllers (`views/`), serializers, models, services, selectors/repositories, permissions, admin and tests where useful.

## Apps

- `core`: shared models, health endpoint, permissions.
- `accounts`: registration, JWT login, current user.
- `learning`: learning paths, modules, lessons, concepts, seed command.
- `practice`: exercises, test cases, submissions, syntax parsing and the code-runner HTTP client (`runner_client.py`). Learner code is never executed in Django.
- `progress`: enrolments, lesson completion, concept progress and weak-area calculation from real data.
- `reminders`: learner reminder settings.
- `course_builder`: create dynamic paths such as Node + React.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_learning_data
# Start ../code-runner first, then:
export CODE_RUNNER_URL=http://localhost:8001
export CODE_RUNNER_TOKEN=change-me-local-development-only
python manage.py runserver 8000
```

Without `DATABASE_URL`, development settings use SQLite for easy local learning. Docker Compose uses PostgreSQL.

## Test and check

```bash
python manage.py check
python manage.py test
```

## Auth

Registration creates a Django user with Django's password hashing. Login returns JWT access/refresh tokens through SimpleJWT. There is no demo-login fallback in the frontend. Production still needs email verification, password reset, rate limiting, refresh-token rotation/blacklisting and a security review.

## Key API endpoints

- `POST /api/auth/register/`, `POST /api/auth/login/`, `POST /api/auth/refresh/`, `GET /api/auth/me/`
- `GET /api/learning-paths/`, `GET /api/learning-paths/<slug>/`, `GET /api/learning-paths/lessons/<id>/`
- `GET /api/practice/exercises/`, `POST /api/practice/submissions/`, `GET /api/practice/submissions/`, `GET /api/practice/submissions/<id>/`
- `GET /api/progress/summary/?path_slug=...`, `GET|POST /api/progress/enrolments/`, `POST /api/progress/lessons/<id>/complete/`
