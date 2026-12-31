/** Data shapes shared by frontend features. They match Django API responses. */
export interface LessonExercise {
  id: number;
  title: string;
  difficulty: string;
}

export interface Lesson {
  id: number;
  title: string;
  summary: string;
  content_markdown: string;
  estimated_minutes: number;
  concept_keys: string[];
  exercises: LessonExercise[];
}

export interface LearningModule {
  id: number;
  week_number: number;
  title: string;
  description: string;
  lessons: Lesson[];
}

export interface LearningPath {
  id: number;
  slug: string;
  title: string;
  description: string;
  level: string;
  estimated_weeks: number;
  modules: LearningModule[];
}

export interface Exercise {
  id: number;
  title: string;
  prompt: string;
  language: string;
  starter_code: string;
  hint: string;
  difficulty: string;
  lesson_id: number | null;
  lesson_title: string;
  concept_keys: string[];
  test_cases: Array<{
    input_data: string;
    expected_output: string;
    is_hidden: boolean;
    explanation: string;
  }>;
}

export interface TestResult {
  index: number;
  is_hidden: boolean;
  status: 'passed' | 'failed' | 'error';
  input_data?: string;
  expected_output?: string;
  actual_output?: string;
  explanation?: string;
  error?: string;
}

export interface SubmissionFeedback {
  id: number;
  exercise_id: number;
  exercise_title: string;
  status: string;
  feedback_kind: 'syntax' | 'logic' | 'runtime' | 'timeout' | 'passed' | 'queued';
  score: number;
  message: string;
  line_number: number | null;
  hint: string;
  passed_tests: number;
  total_tests: number;
  test_results: TestResult[];
  stdout: string;
  stderr: string;
  duration_ms: number;
  created_at: string;
}

export interface ConceptProgress {
  concept_key: string;
  title: string;
  score: number;
  attempts: number;
  status: string;
  suggestion: string;
}

export interface ProgressSummary {
  path_slug: string;
  enrolled: boolean;
  completion_percent: number;
  completed_lessons: number;
  total_lessons: number;
  total_submissions: number;
  passed_submissions: number;
  current_streak_days: number;
  today_task: string;
  today_lesson_id: number | null;
  today_lesson_title: string;
  concepts: ConceptProgress[];
  weak_areas: ConceptProgress[];
}

export interface Enrolment {
  id: number;
  path_slug: string;
  path_title: string;
  status: string;
  started_at: string;
  last_activity_at: string | null;
  completed_at: string | null;
}

export interface LessonCompletion {
  id: number;
  lesson_id: number;
  lesson_title: string;
  completed_at: string;
}

export interface Reminder {
  id: number;
  title: string;
  days_of_week: string[];
  time_local: string;
  timezone: string;
  channel: string;
  is_enabled: boolean;
}

export interface AuthUser {
  id: number;
  name: string;
  email: string;
  role: string;
}

export interface AuthResponse {
  access_token: string;
  refresh_token?: string;
  token_type: string;
  user: AuthUser;
}
