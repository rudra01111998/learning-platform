# Data Model

The model is dynamic: learning content is stored as data, so AI, Node + React and future paths use the same tables and screens.

## Main entities

### User
- `id`, `name`, `email`, `password_hash`, `role`, `created_at`
- Role examples: `learner`, `builder`, `admin`.

### LearningPath
- `id`, `slug`, `title`, `description`, `level`, `estimated_weeks`, `is_published`
- Example slugs: `ai-foundations-12-weeks`, `node-react-starter`.

### Module
- `id`, `path_id`, `title`, `description`, `week_number`, `sort_order`
- Example: Week 1 — Python Core I.

### Lesson
- `id`, `module_id`, `title`, `summary`, `content_markdown`, `sort_order`, `estimated_minutes`
- Lessons contain explanation and examples inside the app.

### Concept / Skill
- `id`, `key`, `title`, `description`
- Example keys: `python.functions`, `python.dictionaries`, `ml.metrics`, `rag.chunking`.
- Lessons and exercises link to concepts so weak areas can be calculated.

### Exercise
- `id`, `lesson_id` or `module_id`, `title`, `prompt`, `language`, `starter_code`, `difficulty`
- `concept_keys`: concepts tested by this exercise.

### ExerciseTestCase
- `id`, `exercise_id`, `input_data`, `expected_output`, `is_hidden`, `explanation`
- Hidden tests prevent hard-coding only visible answers.

### Submission
- `id`, `user_id`, `exercise_id`, `code`, `status`, `feedback_kind`, `score`, `passed_tests`, `total_tests`, `test_results` (JSON, hidden details redacted), `stdout`, `stderr`, `duration_ms`, `created_at`
- `feedback_kind`: `syntax`, `logic`, `runtime`, `timeout`, `passed`, `queued`.

### ConceptProgress
- `id`, `user_id`, `path_id`, `concept_id`, rolling `score`, `best_score`, `last_score`, `attempts`, `error_kinds`, `last_attempt_at`, `completed_at`
- Updated from every real submission; used for weak areas.

### LessonCompletion
- `id`, `user_id`, `lesson_id`, `completed_at` (unique per user+lesson)
- Drives completion percent, today's task and streak together with submissions.

### Reminder
- `id`, `user_id`, `title`, `days_of_week`, `time_local`, `timezone`, `channel`, `is_enabled`
- Channels later: `in_app`, `web_push`, `email`, `calendar`, `mobile_push`.

### Enrolment
- `id`, `user_id`, `path_id`, `status`, `started_at`, `last_activity_at`, `completed_at` (unique per user+path)

## Relationships

```text
User 1---* Enrolment *---1 LearningPath 1---* Module 1---* Lesson
Lesson 1---* Exercise 1---* ExerciseTestCase
User 1---* Submission *---1 Exercise
User 1---* Reminder
Lesson/Exercise *---* Concept
```

## Weak-area calculation

For each concept, combine:

- average exercise score;
- number of attempts;
- repeated syntax/logic/runtime errors;
- incomplete lessons linked to the concept;
- recency, so old mistakes matter less after improvement.

Phase 2 implements this with real rows: each submission moves the rolling concept score 40% toward the new score, error kinds are remembered, and not-started/weak concepts surface first. Later versions can tune weights from real learner data.
