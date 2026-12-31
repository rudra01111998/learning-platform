"""Seed Dushyant's AI path, a Node + React sample path and Week 1-2 content.

Run: python manage.py seed_learning_data
The command is idempotent: running it again updates seed rows instead of
creating duplicates. Week 1 lessons/exercises live as data in
``apps.learning.seed_content.week1`` / ``week2`` so content stays database-driven and
other paths can ship their own seed modules.
"""
from django.core.management.base import BaseCommand

from apps.learning.models import Concept, LearningPath, Lesson, Module
from apps.learning.seed_content import week1, week2
from apps.practice.models import Exercise, ExerciseTestCase

AI_MODULES = [
    (1, "Python Core I", "Variables, data types, lists, dictionaries, loops, functions, files, Git and virtual environments."),
    (2, "Python Core II", "OOP, dataclasses, modules, packages, exceptions, logging and type hints."),
    (3, "Python for APIs and Data", "HTTP, REST, Django/DRF, serializers, SQL, async basics and pytest."),
    (4, "ML Revision with scikit-learn", "NumPy, pandas, pipelines, leakage, metrics and cross-validation."),
    (5, "ANN, CNN and RNN with PyTorch", "Tensors, training loop, loss, optimiser and sequence models."),
    (6, "Improve the YOLO Insect Model", "Dataset quality, augmentation, mAP, precision/recall and inference API."),
    (7, "LLM Fundamentals and APIs", "Tokens, context, embeddings, structured output and tool calling."),
    (8, "RAG from Scratch", "PDF extraction, chunking, embeddings, cosine similarity and citations."),
    (9, "Advanced and Agentic RAG", "Hybrid search, reranking, contextual chunking, corrective search and evals."),
    (10, "Context Engineering, Agents and MCP", "Memory, bounded workflows, MCP, observability and guardrails."),
    (11, "Deployment and Portfolio", "Docker, auth basics, logs, tests, GitHub, résumé and demos."),
    (12, "Targeted Applications", "Remote-role applications, interview feedback and revision."),
]

NODE_REACT_MODULES = [
    (1, "JavaScript and TypeScript Core", "Syntax, functions, arrays, objects, modules and types."),
    (2, "Node and Express APIs", "Routing, middleware, validation and error handling."),
    (3, "Databases and Auth", "PostgreSQL, ORM, JWT and password hashing."),
    (4, "React Foundations", "Components, props, state, effects and forms."),
    (5, "Full-stack Project", "Build, test and deploy a complete Node + React app."),
]


class Command(BaseCommand):
    help = "Seed learning paths, Week 1-2 lessons, concepts and practice exercises."

    def handle(self, *args, **options):
        concepts = {}
        for key, title, description in [*week1.CONCEPTS, *week2.CONCEPTS]:
            concepts[key], _ = Concept.objects.update_or_create(
                key=key, defaults={"title": title, "description": description}
            )

        ai_path = self._seed_path(
            slug="ai-foundations-12-weeks",
            title="AI Foundations to Remote-Ready Developer",
            description="Dushyant's 12-week path: core Python, ML/DL revision, YOLO, LLM/RAG, agents, evals and portfolio.",
            level="beginner-to-intermediate",
            weeks=12,
            modules=AI_MODULES,
        )
        self._seed_path(
            slug="node-react-starter",
            title="Node + React Starter",
            description="Sample dynamic path proving another learner can learn a different topic with the same screens.",
            level="beginner",
            weeks=5,
            modules=NODE_REACT_MODULES,
        )

        week1_lessons = self._seed_week_lessons(ai_path, concepts, week1, 1)
        self._seed_week_exercises(week1_lessons, concepts, week1)
        week2_lessons = self._seed_week_lessons(ai_path, concepts, week2, 2)
        self._seed_week_exercises(week2_lessons, concepts, week2)

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded learning paths, {len(week1_lessons)} Week 1 lessons, "
                f"{len(week2_lessons)} Week 2 lessons and "
                f"{len(week1.EXERCISES) + len(week2.EXERCISES)} practice exercises."
            )
        )

    def _seed_week_lessons(self, ai_path, concepts, content, week_number):
        """Create/update one week's lessons by sort order.

        Keying by (module, sort_order) repurposes the generic Phase 1
        placeholder lesson as the week's first lesson instead of leaving a duplicate
        first lesson, and keeps re-runs idempotent.
        """
        module = ai_path.modules.get(week_number=week_number)
        lessons = {}
        for item in content.LESSONS:
            lesson = (
                Lesson.objects.filter(module=module, sort_order=item["sort_order"])
                .order_by("id")
                .first()
            )
            defaults = {
                "title": item["title"],
                "summary": item["summary"],
                "content_markdown": item["content_markdown"],
                "estimated_minutes": item["estimated_minutes"],
            }
            if lesson is None:
                lesson = Lesson.objects.create(
                    module=module, sort_order=item["sort_order"], **defaults
                )
            else:
                for field, value in defaults.items():
                    setattr(lesson, field, value)
                lesson.save(update_fields=[*defaults, "updated_at"])
            lesson.concepts.set([concepts[key] for key in item["concepts"]])
            lessons[item["sort_order"]] = lesson
        return lessons

    def _seed_week_exercises(self, lessons, concepts, content):
        for item in content.EXERCISES:
            exercise, _ = Exercise.objects.update_or_create(
                title=item["title"],
                defaults={
                    "lesson": lessons[item["lesson_sort_order"]],
                    "prompt": item["prompt"],
                    "language": "python",
                    "starter_code": item["starter_code"],
                    "hint": item["hint"],
                    "difficulty": item["difficulty"],
                },
            )
            exercise.concepts.set([concepts[key] for key in item["concepts"]])
            seeded_inputs = []
            for input_data, expected, hidden, explanation in item["tests"]:
                seeded_inputs.append(input_data)
                ExerciseTestCase.objects.update_or_create(
                    exercise=exercise,
                    input_data=input_data,
                    defaults={
                        "expected_output": expected,
                        "is_hidden": hidden,
                        "explanation": explanation,
                    },
                )
            # Remove stale seed test cases if the content module changed a
            # test input, so re-seeding converges instead of accumulating.
            exercise.test_cases.exclude(input_data__in=seeded_inputs).delete()

    def _seed_path(self, slug, title, description, level, weeks, modules):
        path, _ = LearningPath.objects.update_or_create(
            slug=slug,
            defaults={
                "title": title,
                "description": description,
                "level": level,
                "estimated_weeks": weeks,
                "is_published": True,
            },
        )
        for week, module_title, module_description in modules:
            module, _ = Module.objects.update_or_create(
                path=path,
                week_number=week,
                defaults={
                    "title": module_title,
                    "description": module_description,
                    "sort_order": week,
                },
            )
            # Generic starter lesson per module, keyed by sort_order so the
            # Week 1/2 seeding above can repurpose the first one in place.
            lesson = (
                Lesson.objects.filter(module=module, sort_order=1)
                .order_by("id")
                .first()
            )
            if lesson is None:
                Lesson.objects.create(
                    module=module,
                    title=f"Start here: {module_title}",
                    summary=module_description,
                    content_markdown=(
                        f"# {module_title}\n\n{module_description}\n\n"
                        "Learn inside the app, then complete the linked practice task. "
                        "Write code yourself first; use hints before solutions."
                    ),
                    estimated_minutes=45,
                    sort_order=1,
                )
        return path
