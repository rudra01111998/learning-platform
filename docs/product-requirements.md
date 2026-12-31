# Product Requirements

## Problem

Dushyant wants one place to learn and practise without jumping between many websites. He needs to know:

- What should I learn today?
- What have I completed?
- Where am I weak or missing concepts?
- How do I practise coding and know if my answer is wrong because of syntax, logic or runtime errors?
- How do I stay consistent after office hours with reminders and follow-up?

The platform must be dynamic. Dushyant's path is AI. Another learner may choose Node + React, Java, data science, or another topic.

## Users

1. **Learner:** follows a path, reads lessons, practises, sees progress and weak areas.
2. **Course builder / mentor:** creates or edits learning paths, modules, lessons and exercises.
3. **Admin:** manages users, paths and safety settings. Admin is a later phase.

## Core features

### Learning paths
- A path has modules, lessons, exercises, concepts/skills and a weekly schedule.
- Paths are data, not hard-coded screens. AI and Node + React use the same UI.
- A learner can enrol in a path and see today's task.

### Lessons
- Lesson content lives inside the app: explanation, examples, key points and a small task.
- Each lesson links to concepts, for example `python.functions` or `rag.chunking`.
- Lessons can later support video, diagrams and downloadable notes.

### Practice and code checking
- Learner writes code in the app editor.
- Feedback separates:
  - **Syntax error:** code cannot be parsed, for example missing colon or bracket.
  - **Logic error:** code runs but output/test cases are wrong.
  - **Runtime error:** code crashes while running, for example division by zero.
  - **Passed:** all visible and hidden tests pass.
- Hints should guide first; full solutions should be revealed only after attempts.

### Progress and weak areas
- Track lesson completion, exercise attempts, scores, time and concepts.
- Weak areas are calculated from low scores, repeated errors and incomplete concepts.
- Dashboard shows today's task, streak, completion and top weak areas.

### Reminders and follow-up
- Learner sets reminder days/times and channel preferences.
- Phase 1 stores reminder settings. Later phases add web push, email, Google Calendar and mobile push.
- Weekly review shows completed work, missed work and next focus.

### Web and mobile
- Responsive Angular web app first.
- PWA install/offline basics next.
- Capacitor wrapper later if app-store mobile apps are needed.

## Non-goals for Phase 0/1

- No public launch, payments or social features.
- No unsafe code execution in the backend.
- No claim that auth is production-ready yet.
- No GitHub push until Dushyant connects Git access and confirms the repository.

## Success criteria for the first usable version

- Dushyant can log in, open today's AI task, read a lesson and attempt a Python exercise.
- The app can tell syntax feedback from logic feedback.
- Progress shows at least one weak area with a suggested practice task.
- A second path, such as Node + React, can be added as data without changing Angular screens.
