"""Seed Dushyant's AI path, a Node + React sample path and Python exercises.

Run: python manage.py seed_learning_data
The command is idempotent: running it again updates seed rows instead of
creating duplicates.
"""
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from apps.learning.models import Concept, LearningPath, Lesson, Module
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

CONCEPTS = [
    ("python.variables", "Python variables"),
    ("python.lists", "Python lists"),
    ("python.dictionaries", "Python dictionaries"),
    ("python.functions", "Python functions"),
    ("python.loops", "Python loops"),
    ("python.strings", "Python strings"),
    ("python.conditions", "Python conditions"),
    ("python.json", "JSON in Python"),
    ("python.exceptions", "Python exceptions"),
]

EXERCISES = [
    {
        "title": "Sum a list of numbers",
        "prompt": "Write a function `sum_numbers(numbers)` that returns the sum of all numbers in the list. Do not use the built-in `sum()` function.",
        "starter_code": "def sum_numbers(numbers):\n    # Write your code here\n    pass\n",
        "difficulty": "easy",
        "concepts": ["python.lists", "python.functions", "python.loops"],
        "tests": [("[1, 2, 3]", "6", False, "1 + 2 + 3 = 6"), ("[]", "0", False, "Empty list sum is 0"), ("[-2, 5, 10]", "13", True, "Hidden test")],
    },
    {
        "title": "Count words in a sentence",
        "prompt": "Write `count_words(sentence)` that returns a dictionary of word counts. Convert words to lowercase.",
        "starter_code": "def count_words(sentence):\n    counts = {}\n    # Write your code here\n    return counts\n",
        "difficulty": "easy",
        "concepts": ["python.dictionaries", "python.strings", "python.loops"],
        "tests": [("'AI is AI'", "{'ai': 2, 'is': 1}", False, "Lowercase before counting"), ("''", "{}", True, "Hidden test")],
    },
    {
        "title": "Find the largest number",
        "prompt": "Write `largest(numbers)` that returns the largest number without using `max()`. Return None for an empty list.",
        "starter_code": "def largest(numbers):\n    # Write your code here\n    pass\n",
        "difficulty": "easy",
        "concepts": ["python.lists", "python.conditions", "python.loops"],
        "tests": [("[3, 9, 4]", "9", False, "9 is largest"), ("[]", "None", False, "No largest value")],
    },
    {
        "title": "Read JSON safely",
        "prompt": "Write `get_name(data)` that returns data['user']['name'] if present, otherwise returns 'Unknown'. Use safe dictionary access.",
        "starter_code": "def get_name(data):\n    # Write your code here\n    pass\n",
        "difficulty": "medium",
        "concepts": ["python.dictionaries", "python.json", "python.exceptions"],
        "tests": [("{'user': {'name': 'Dushyant'}}", "Dushyant", False, "Nested dictionary"), ("{}", "Unknown", False, "Missing keys should not crash")],
    },
]


class Command(BaseCommand):
    help = "Seed learning paths, lessons, concepts and practice exercises."

    def handle(self, *args, **options):
        concepts = {}
        for key, title in CONCEPTS:
            concepts[key], _ = Concept.objects.update_or_create(
                key=key, defaults={"title": title, "description": f"Concept: {title}"}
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

        first_lesson = ai_path.modules.order_by("sort_order").first().lessons.first()
        first_lesson.concepts.set([
            concepts["python.variables"], concepts["python.lists"],
            concepts["python.dictionaries"], concepts["python.functions"],
        ])
        first_lesson.content_markdown = """# Python Core I

## Goal
Write small Python programs yourself without copying from AI.

## Concepts
- Variables store values.
- Lists keep ordered items.
- Dictionaries store key-value pairs.
- Functions take input and return output.

## Example
```python
def total_price(prices):
    total = 0
    for price in prices:
        total += price
    return total
```

## Practice
Complete the linked exercises. If you get stuck, read the error, try for 25 minutes, then ask for a hint.
"""
        first_lesson.save(update_fields=["content_markdown"])

        for item in EXERCISES:
            exercise, _ = Exercise.objects.update_or_create(
                title=item["title"],
                defaults={
                    "lesson": first_lesson,
                    "prompt": item["prompt"],
                    "language": "python",
                    "starter_code": item["starter_code"],
                    "difficulty": item["difficulty"],
                },
            )
            exercise.concepts.set([concepts[key] for key in item["concepts"]])
            for input_data, expected, hidden, explanation in item["tests"]:
                ExerciseTestCase.objects.update_or_create(
                    exercise=exercise,
                    input_data=input_data,
                    defaults={
                        "expected_output": expected,
                        "is_hidden": hidden,
                        "explanation": explanation,
                    },
                )

        self.stdout.write(self.style.SUCCESS("Seeded learning paths and practice exercises."))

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
            Lesson.objects.update_or_create(
                module=module,
                title=f"Start here: {module_title}",
                defaults={
                    "summary": module_description,
                    "content_markdown": (
                        f"# {module_title}\n\n{module_description}\n\n"
                        "Learn inside the app, then complete the linked practice task. "
                        "Write code yourself first; use hints before solutions."
                    ),
                    "estimated_minutes": 45,
                    "sort_order": 1,
                },
            )
        return path
