# Roadmap

## Phase 0 — Product and architecture
- Requirements, architecture, data model and security design. **Done.**

## Phase 1 — Scaffold / MVP foundation
- Angular feature-module structure and navigable pages.
- Django + DRF modular backend, seed AI and Node + React paths, sample exercises.
- Docker Compose and local run instructions.
- **Done.**

## Phase 2 — Real accounts, persistent progress, safe code runner
- Isolated Python code-runner service with syntax/logic/runtime/timeout/passed feedback, per-test results, hints and hidden-test protection. **Done.**
- Django practice flow calls the runner over HTTP; graceful `queued` submissions when it is unavailable. **Done.**
- Enrolments, lesson completion, submission history and weak-area calculation from real per-user data. **Done.**
- Removed frontend demo-login and seed-data fallbacks; clear API error handling. **Done.**
- Still to do: email verification, password reset, refresh-token rotation/blacklisting, rate limiting, builder/admin permissions for course-builder writes, and seeding Dushyant's full Week 1–4 lessons/exercises.

## Phase 3 — Learning experience
- Rich lesson rendering, diagrams, quizzes and spaced revision.
- Weak-area recommendations and weekly review.
- Course-builder CRUD for paths/modules/lessons/exercises.
- JavaScript/TypeScript code runner for Node + React learners, same isolation rules.
- Mentor/builder permissions.

## Phase 4 — Reminders and mobile
- Web push/PWA notifications and service worker/offline lesson reading.
- Email and Google Calendar reminder options.
- Capacitor Android/iOS wrapper if needed.

## Phase 5 — Production
- GitHub CI/CD, staging/production deployment, HTTPS, backups, monitoring.
- Stronger sandbox (gVisor/Firecracker or dedicated runner host), queue + per-user rate limits for submissions, security review/penetration test.
- Analytics for learning outcomes, not vanity metrics.

## Content plan for Dushyant's AI path

- Weeks 1–4: core Python, APIs/data, ML revision.
- Weeks 5–8: ANN/CNN/RNN, YOLO improvement, LLM APIs, RAG from scratch.
- Weeks 9–12: advanced/agentic RAG, context engineering, MCP, evals, deployment, portfolio and applications.
