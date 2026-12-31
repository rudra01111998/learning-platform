"""Week 2 Python-core-II seed content for Dushyant's AI path.

Same contract as ``week1``: data only, written to the database by the
idempotent seed command. Exercise tests use the code-runner format
(single literal argument, literal-or-string expected output).
``solution`` and ``wrong_code`` are never stored in the database or sent
to the frontend; tests use them to prove a correct solution passes and a
common wrong solution fails.

Starter code puts the class first and the exercise function last. The
runner is told the exercise function name from the starter code (last
top-level ``def``), so methods such as ``__init__`` are never mistaken
for the exercise function.
"""

CONCEPTS = [
    ("python.oop", "Object-oriented programming", "Classes, objects, methods, __init__ and self."),
    ("python.inheritance", "Inheritance", "Child classes, method overriding and super()."),
    ("python.dataclasses", "Dataclasses", "@dataclass, generated __init__/__eq__/__repr__ and field(default_factory=...)."),
    ("python.modules", "Modules and packages", "import, packages, project structure and the __main__ guard."),
    ("python.logging", "Logging", "logging levels and why print() is not logging."),
    ("python.type_hints", "Type hints", "Annotating parameters and return values; hints do not convert data."),
    ("python.clean_functions", "Clean function design", "Small functions, clear names, docstrings, pure vs side-effect functions."),
    # python.exceptions already seeded by Week 1 and reused here.
]

LESSONS = [
    {
        "sort_order": 1,
        "title": "Week 2: Classes and Objects",
        "summary": "Bundle data and behaviour together: class, object, __init__, self and methods.",
        "estimated_minutes": 75,
        "concepts": ["python.oop"],
        "content_markdown": """# Classes and Objects

## Goal
By the end of this lesson you can define a class, create objects from it, store data on each object with `__init__`, and give objects behaviour with methods. Type every example yourself.

## Why classes?
In Week 1, related data lived in separate variables or dictionaries, and functions acted on them from outside. A class bundles the data and the functions that belong together, so a `Student` carries its own name and age and knows how to describe itself.

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        return f"{self.name} is {self.age} years old"

asha = Student("Asha", 24)
ravi = Student("Ravi", 31)
print(asha.describe())   # Asha is 24 years old
print(ravi.describe())   # Ravi is 31 years old
```

## The four words
- **Class** — the blueprint: `class Student:`
- **Object / instance** — one real thing made from the blueprint: `asha`
- **Attribute** — data stored on the object: `asha.name`
- **Method** — a function defined inside the class: `describe`

## __init__ and self
`__init__` runs automatically when you create an object. `Student("Asha", 24)` calls `__init__` with those values. `self` means "this particular object" — `self.name = name` stores the value on the object being created, so Asha and Ravi keep separate names. Every method takes `self` as its first parameter, but you never pass it yourself: `asha.describe()` passes `asha` as `self` automatically.

## Methods can change the object
```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

account = BankAccount(500)
print(account.deposit(200))   # 700
print(account.balance)        # 700 — the object itself changed
```

## Common mistakes
- Forgetting `self` in a method: `def deposit(amount):` — Python still passes the object, so the call breaks with a TypeError.
- Forgetting `self.` when storing: `name = name` inside `__init__` creates a local variable that disappears; the object remembers nothing.
- Printing inside a method when the caller needs the value. Return the value; let the caller decide to print.
- Calling the class instead of the object: `Student.describe()` has no object, so `self` is missing.

## Small task
Complete **Student profile**, **Bank account deposit** and **Rectangle measurements** below. Then explain in your own words what `self` refers to when `ravi.describe()` runs.
""",
    },
    {
        "sort_order": 2,
        "title": "Week 2: Instance vs Class Attributes, __str__ and Encapsulation",
        "summary": "Shared vs per-object data, the mutable class-attribute trap, readable objects and protecting internal state.",
        "estimated_minutes": 75,
        "concepts": ["python.oop"],
        "content_markdown": """# Instance vs Class Attributes, __str__ and Encapsulation

## Goal
You will learn which data belongs to each object and which belongs to the whole class, avoid the most famous Python class trap, make objects print readably, and protect internal state.

## Two kinds of attributes
```python
class Counter:
    total_created = 0          # class attribute: one copy, shared

    def __init__(self, label):
        self.label = label     # instance attribute: one copy per object
        Counter.total_created += 1
```

Use a class attribute for facts about the whole class (a count, a constant like `MAX_SIZE = 100`). Use instance attributes for facts about one object (its name, its balance).

## The mutable class-attribute trap
```python
class Basket:
    items = []                 # WRONG: every basket shares this one list

    def add(self, item):
        self.items.append(item)

first, second = Basket(), Basket()
first.add("apple")
print(second.items)            # ['apple'] — second basket is not empty!
```

A list defined on the class is one list shared by all objects. The fix is to create the list inside `__init__`, so each object gets its own:

```python
class Basket:
    def __init__(self):
        self.items = []        # a fresh list per basket
```

Rule: never put a mutable value (list, dict, set) as a class attribute unless sharing is exactly what you want.

## __str__ and __repr__
Without help, printing an object shows something useless like `<__main__.Product object at 0x...>`. Define `__str__` for the friendly text users should see, and `__repr__` for the precise text developers see while debugging.

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price:.2f}"

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price!r})"

print(Product("Pen", 10))      # Pen - 10.00
```

Both methods must **return** a string. Printing inside them and returning nothing causes an error.

## Encapsulation basics
Encapsulation means outside code uses methods instead of touching internal data directly. By convention, a leading underscore means "internal, please do not touch": `self._balance`. It is a signal, not a lock. The benefit: the class can protect its rules in one place.

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    def withdraw(self, amount):
        if amount > self._balance:
            return "insufficient funds"
        self._balance -= amount
        return self._balance
```

Now nobody can set a negative balance by accident, because every change goes through a method that checks the rule.

## Common mistakes
- Mutable class attribute shared by all objects (the basket trap above).
- Writing `self.total_created += 1` when you mean the class counter — that creates a per-object copy and the class total never moves. Write `Counter.total_created += 1`.
- `__str__` that prints instead of returning.
- Treating `_balance` as truly private. It is a convention; discipline keeps it internal.

## Small task
Complete **Two separate baskets**, **Product label** and **Count created objects**. For the basket exercise, first predict what the wrong version prints, then check.
""",
    },
    {
        "sort_order": 3,
        "title": "Week 2: Inheritance, Overriding and super()",
        "summary": "Reuse a parent class, replace behaviour in a child class, and initialise the parent correctly.",
        "estimated_minutes": 75,
        "concepts": ["python.inheritance", "python.oop"],
        "content_markdown": """# Inheritance, Overriding and super()

## Goal
You will build a child class that reuses a parent class, change one behaviour in the child, and use `super()` so the parent part is set up correctly.

## A child class reuses the parent
```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof"

print(Dog("Bruno").speak())    # Bruno says Woof
```

`Dog` inherits `__init__` and `name` from `Animal`. Defining `speak` again in `Dog` is called **overriding**: Python uses the child's version for dog objects. The parent version still exists for plain animals.

## super() — call the parent on purpose
When a child needs extra data, its `__init__` must still run the parent's `__init__`, or the parent attributes never get created:

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)   # set up name and salary
        self.bonus = bonus               # then add the extra part

    def total_pay(self):
        return self.salary + self.bonus
```

Forget `super().__init__(...)` and `manager.name` raises AttributeError, because nobody stored it. This is the most common inheritance bug.

## Override, then extend
A child method can also reuse the parent method and add to it:

```python
class Shape:
    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius * self.radius
```

Use inheritance when the child truly **is a** kind of the parent (a dog is an animal, a manager is an employee). If you only need one helper, a plain function or composition (an object holding another object) is usually cleaner. Deep inheritance trees become hard to follow; keep them shallow.

## Common mistakes
- Forgetting `super().__init__()` in the child, then wondering why parent attributes are missing.
- Overriding with a different method name by typo (`speek`), so Python quietly uses the parent version.
- Copy-pasting the parent's code into the child instead of inheriting — now every fix must be made twice.
- Inheriting just to reuse one small method, creating a confusing relationship.

## Small task
Complete **Dog speaks**, **Manager total pay** and **Circle area**. In the manager exercise, remove the `super()` line in your head and predict the exact error before you run anything.
""",
    },
    {
        "sort_order": 4,
        "title": "Week 2: Dataclasses",
        "summary": "Let Python write __init__, __repr__ and __eq__ for data-holding classes; use default_factory for mutable defaults.",
        "estimated_minutes": 60,
        "concepts": ["python.dataclasses", "python.oop"],
        "content_markdown": """# Dataclasses

## Goal
Many classes only hold data: a point, a book, a user record. Writing `__init__`, `__repr__` and `__eq__` by hand for each one is repetitive and error-prone. A dataclass generates them from type-annotated fields.

## From manual class to dataclass
```python
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p1 = Point(1, 2)
p2 = Point(1, 2)
print(p1)          # Point(x=1, y=2)   — generated __repr__
print(p1 == p2)    # True               — generated __eq__ compares fields
```

With a plain class, `p1 == p2` is False, because plain objects compare by identity (are they the same object in memory?), not by their data. For data records, field-by-field equality is almost always what you want.

## Defaults, and the mutable-default trap
```python
from dataclasses import dataclass, field

@dataclass
class Team:
    name: str
    members: list = field(default_factory=list)
```

Writing `members: list = []` is refused by dataclasses with a ValueError, because one shared list for every team is the basket trap from the previous lesson. `field(default_factory=list)` means "call `list()` fresh for each new object", so every team gets its own members list. Use `default_factory` for list, dict and set defaults, always.

Simple immutable defaults are fine directly: `country: str = "India"`. Fields with defaults must come after fields without defaults.

## When to use a dataclass
- The class mainly stores data with a little behaviour: records, configuration, API payloads, ML experiment settings.
- You want readable printing and equality for free.

Use a plain class when behaviour is the main point and data is internal (a bank account protecting its balance, a connection manager). Dataclasses can still have methods — add them normally below the fields. `@dataclass(frozen=True)` makes instances immutable, useful for values that must never change after creation.

## Common mistakes
- `members: list = []` instead of `field(default_factory=list)` — dataclass raises ValueError immediately.
- Forgetting the `@dataclass` decorator, so fields are just class attributes and `Point(1, 2)` fails.
- Expecting type hints to enforce types. `Point("a", "b")` is accepted; hints describe, they do not check.
- Putting a field with a default before a field without one.

## Small task
Complete **Equal points** and **Team members**. Explain why the plain-class version of the point exercise returns False.
""",
    },
    {
        "sort_order": 5,
        "title": "Week 2: Modules, Packages and Project Structure",
        "summary": "Split code into files with import, organise a package, and guard runnable code with __main__.",
        "estimated_minutes": 60,
        "concepts": ["python.modules", "python.clean_functions"],
        "content_markdown": """# Modules, Packages and Project Structure

## Goal
Real projects are many files, not one giant script. You will learn how `import` connects files, how folders become packages, and how to make a file both importable and runnable.

## A module is one .py file
If `greetings.py` contains `def greet(name): ...`, another file can use it:

```python
import greetings
print(greetings.greet("Asha"))

from greetings import greet
print(greet("Asha"))
```

Python also ships a large standard library of ready modules. Use them instead of rewriting maths:

```python
import math
import statistics

print(round(math.pi * 10 * 10, 2))     # area of a circle, radius 10
print(statistics.mean([10, 20, 30]))   # 20.0
```

Guessing `pi = 3` or writing your own average when `statistics` exists is how small errors enter a project.

## A package is a folder of modules
```text
my_tool/
    __init__.py
    main.py          # entry point: reads input, prints output
    calculator.py    # pure logic functions
    storage.py       # reading and writing data
    errors.py        # custom exceptions
```

`__init__.py` marks the folder as a package so imports like `from my_tool.calculator import add` work. Keep one job per file: logic in one module, input/output in another. That separation is exactly how this learning platform's Django apps and Angular features are organised — routes, services and models in separate files.

## The __main__ guard
When Python runs a file directly, its `__name__` is `"__main__"`. When another file imports it, `__name__` is the module name. So:

```python
def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(greet("Dushyant"))
```

Running the file prints the greeting. Importing it only defines the function and prints nothing. Without the guard, importing a module runs all its top-level code — prints, input prompts, even network calls — which breaks reuse and testing. In this app's practice runner your code is imported, not run as `__main__`, so guarded demo code stays silent and your function must return its result.

## Common mistakes
- Naming your file `math.py` or `random.py`, shadowing the standard library module you wanted to import.
- Circular imports: `a.py` imports `b.py` which imports `a.py`. Usually a sign the shared code belongs in a third module.
- Putting runnable demo code at top level without the `__main__` guard.
- One giant file for everything, so nothing can be reused or tested alone.

## Small task
Complete **Module-style greeting** and **Average with statistics**. Then sketch the folder layout for your Week 2 command-line tool before writing it.
""",
    },
    {
        "sort_order": 6,
        "title": "Week 2: Exceptions — try, except, else, finally and Custom Errors",
        "summary": "Handle expected failures precisely, raise your own errors, and never swallow bugs silently.",
        "estimated_minutes": 75,
        "concepts": ["python.exceptions", "python.clean_functions"],
        "content_markdown": """# Exceptions: try, except, else, finally and Custom Errors

## Goal
Programs meet bad input, missing keys and division by zero. You will handle expected failures precisely, raise clear errors for broken rules, and avoid hiding real bugs.

## The four blocks
```python
def parse_age(text):
    try:
        age = int(text)
    except ValueError:
        return -1
    else:
        return age
    finally:
        pass  # cleanup that must always run goes here
```

- `try` — code that might fail.
- `except ValueError` — runs only for that specific failure.
- `else` — runs only when nothing failed.
- `finally` — always runs, success or failure. Use it for cleanup like closing files. Never `return` from `finally`: it silently overrides every other return and swallows exceptions.

## Catch narrowly, never swallow
```python
try:
    age = int(text)
except Exception:
    age = 0
```

This catches everything, including your own typos and bugs, and quietly replaces them with a wrong value. The program keeps running with corrupted data and nobody knows. Catch the specific exception you expect (`ValueError`, `KeyError`, `ZeroDivisionError`), and decide a deliberate result for that case only.

## Raise errors for broken rules
When input breaks a rule your code cannot handle, raise instead of returning a magic value:

```python
def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age
```

## Custom exceptions
For domain rules, define your own exception class so callers can catch exactly that situation:

```python
class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, balance):
        self._balance = balance

    def withdraw(self, amount):
        if amount > self._balance:
            raise InsufficientFundsError("insufficient funds")
        self._balance -= amount
        return self._balance
```

The caller decides what to show the user; the account class only enforces the rule. Returning a negative balance instead would hide the problem inside the data.

## Common mistakes
- Bare `except:` or `except Exception:` that swallows bugs.
- Returning a sentinel like 0 that looks like a real answer, instead of the agreed error value.
- `return` inside `finally`, overriding the real result.
- Catching an exception and doing nothing (`pass`), so failure looks like success.
- Raising a generic Exception with no message; name the problem.

## Small task
Complete **Parse age safely**, **Withdraw with custom error** and **Divide with finally**. For each, name the exact exception type being handled.
""",
    },
    {
        "sort_order": 7,
        "title": "Week 2: Type Hints and Clean Function Design",
        "summary": "Annotate functions honestly, keep them small and pure where possible, and name things clearly.",
        "estimated_minutes": 60,
        "concepts": ["python.type_hints", "python.clean_functions", "python.functions"],
        "content_markdown": """# Type Hints and Clean Function Design

## Goal
You will write functions another developer can understand at a glance: honest type hints, small single-job bodies, clear names, short docstrings, and no surprise side effects.

## Type hints describe, they do not convert
```python
def total_price(prices: list[float]) -> float:
    return round(sum(prices), 2)
```

Hints tell readers and tools what should go in and come out. Python does **not** enforce or convert them at runtime. If prices arrive from user input as text, `["10", "20"]`, then `sum(prices)` still crashes — your code must convert with `float()` itself. Believing the hint converts data is a classic beginner trap.

Useful hints: `int`, `float`, `str`, `bool`, `list[int]`, `dict[str, int]`, and `float | None` when a value may be missing.

## Small functions, one job
A function should do one thing and fit on one screen. If you need "and" to describe it ("validates and saves and emails"), split it. Small functions are easy to test in this app's runner and easy to reuse in the CLI tool.

## Pure functions vs side effects
A pure function returns a result and changes nothing outside itself. Same input, same output, every time.

```python
def sorted_copy(numbers: list[int]) -> list[int]:
    return sorted(numbers)        # original list untouched
```

Compare `numbers.sort()`, which mutates the caller's list in place. Mutating inputs surprises callers and creates bugs far from the cause. Prefer returning new values; reserve side effects (printing, writing files, logging) for the outer layer of the program, like `main()`.

## Names and docstrings
- Names say what, not how: `total_marks`, `is_adult`, `parse_age`. Avoid `data`, `temp`, `x2`.
- A one-line docstring states the contract: what goes in, what comes out, what can go wrong.

```python
def parse_age(text: str) -> int:
    \"\"\"Return the age as an int, or -1 if text is not a number.\"\"\"
```

## Common mistakes
- Trusting hints to convert or validate data.
- Mutating a list argument with `.sort()` or `.append()` when the caller still needs the original.
- One huge function mixing input, logic and printing, impossible to test.
- Vague names that force the reader to decode every line.

## Small task
Complete **Total price from text** and **Sorted without mutating**. Add a one-line docstring and type hints to both, even though the tests check behaviour.
""",
    },
    {
        "sort_order": 8,
        "title": "Week 2: Logging and Your Command-Line Tool Project",
        "summary": "Record what your program did with logging levels, then build the Week 2 CLI tool in clean modules.",
        "estimated_minutes": 90,
        "concepts": ["python.logging", "python.modules", "python.exceptions", "python.clean_functions"],
        "content_markdown": """# Logging and Your Command-Line Tool Project

## Goal
You will replace scattered `print` debugging with proper logging, then assemble everything from Week 2 into the output project: a small command-line tool split into clean modules with error handling.

## Why logging, not print
`print` is for the user. Logging is for you, the developer, recording what the program did so problems can be diagnosed later. Every log record has a level:

- `DEBUG` — detailed detail for development.
- `INFO` — normal events: started, finished, saved.
- `WARNING` — something odd but handled: bad input, retrying.
- `ERROR` — something failed.
- `CRITICAL` — the program cannot continue.

```python
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

logger.info("tool started")
logger.warning("unknown command: %s", command)
logger.error("could not read file: %s", path)
```

Use `%s` placeholders instead of f-strings in log calls; the message is only formatted if the level is enabled. Configure logging once in `main()`, and get a module logger with `logging.getLogger(__name__)` in each file, so records show which module spoke.

## The Week 2 output project
Build a small command-line tool — for example a marks calculator, expense tracker or study-session logger — with this structure:

```text
my_tool/
    __init__.py
    main.py        # entry point: parse command, print result, configure logging
    core.py        # pure logic functions with type hints and docstrings
    models.py      # a dataclass or small class for your data
    errors.py      # your custom exception(s)
    storage.py     # save/load data (JSON file is enough)
```

Requirements, one per Week 2 topic:
- At least one class or dataclass holding the data, with `__str__` or dataclass repr.
- Logic in pure, typed, documented functions in `core.py`; `main.py` only handles input/output.
- A custom exception for a broken rule, caught in `main()` and shown as a friendly message — no traceback for expected errors, no silent swallowing.
- Logging at INFO for normal runs and WARNING/ERROR for problems.
- `if __name__ == "__main__":` guard in `main.py`.
- Run it, break it with bad input on purpose, and fix what you find. Write a short README: what it does, how to run it, one example.

The dispatch idea at the heart of the tool — read a command, call the matching function, handle unknown commands politely — is practised in the **Command dispatcher** exercise below, and log formatting in **Format a log line**.

## Common mistakes
- `print` everywhere for debugging, then shipping it to users.
- Logging at ERROR for normal events, so real errors get ignored.
- One file containing logic, storage, printing and error handling mixed together.
- Catching every exception in `main()` and printing "something went wrong" with no log record of what.

## Small task
Complete **Format a log line** and **Command dispatcher**, then build the CLI tool described above and show it running with one good command and one bad command.
""",
    },
]

EXERCISES = [
    {
        "title": "Student profile",
        "lesson_sort_order": 1,
        "prompt": "Define a `Student` class with `__init__(self, name, age)` and a `describe(self)` method returning text like `Dushyant is 27 years old`. Then `student_profile(data)` receives `[name, age]`, creates a Student and returns `describe()`. Return the text; do not print it.",
        "starter_code": "class Student:\n    def __init__(self, name, age):\n        # Store name and age on self\n        pass\n\n    def describe(self):\n        # Return the description text\n        pass\n\n\ndef student_profile(data):\n    name, age = data\n    # Create a Student and return describe()\n    pass\n",
        "difficulty": "easy",
        "hint": "In __init__, write self.name = name and self.age = age. describe returns an f-string.",
        "concepts": ["python.oop"],
        "tests": [("['Dushyant', 27]", "Dushyant is 27 years old", False, "Name and age from the object"), ("['Asha', 24]", "Asha is 24 years old", True, "Hidden test")],
        "solution": "class Student:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def describe(self):\n        return f\"{self.name} is {self.age} years old\"\n\n\ndef student_profile(data):\n    name, age = data\n    return Student(name, age).describe()\n",
        "wrong_code": "class Student:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\n    def describe(self):\n        print(f\"{self.name} is {self.age} years old\")\n\n\ndef student_profile(data):\n    name, age = data\n    return Student(name, age).describe()\n",
    },
    {
        "title": "Bank account deposit",
        "lesson_sort_order": 1,
        "prompt": "Define a `BankAccount` class storing `balance` in `__init__`, with a `deposit(self, amount)` method that adds the amount and returns the new balance. `deposit_money(data)` receives `[balance, amount]` and returns the balance after depositing.",
        "starter_code": "class BankAccount:\n    def __init__(self, balance):\n        self.balance = balance\n\n    def deposit(self, amount):\n        # Add amount to self.balance and return it\n        pass\n\n\ndef deposit_money(data):\n    balance, amount = data\n    account = BankAccount(balance)\n    # Deposit and return the new balance\n    pass\n",
        "difficulty": "easy",
        "hint": "Every method needs self first. Inside deposit, self.balance += amount, then return self.balance.",
        "concepts": ["python.oop"],
        "tests": [("[500, 200]", "700", False, "500 + 200"), ("[0, 50]", "50", False, "Starting from zero"), ("[250, 75]", "325", True, "Hidden test")],
        "solution": "class BankAccount:\n    def __init__(self, balance):\n        self.balance = balance\n\n    def deposit(self, amount):\n        self.balance += amount\n        return self.balance\n\n\ndef deposit_money(data):\n    balance, amount = data\n    return BankAccount(balance).deposit(amount)\n",
        "wrong_code": "class BankAccount:\n    def __init__(self, balance):\n        self.balance = balance\n\n    def deposit(amount):\n        self.balance += amount\n        return self.balance\n\n\ndef deposit_money(data):\n    balance, amount = data\n    return BankAccount(balance).deposit(amount)\n",
    },
    {
        "title": "Rectangle measurements",
        "lesson_sort_order": 1,
        "prompt": "Define a `Rectangle` class with `width` and `height`, an `area(self)` method and a `perimeter(self)` method. `rectangle_measurements(data)` receives `[width, height]` and returns `[area, perimeter]`.",
        "starter_code": "class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        pass\n\n    def perimeter(self):\n        pass\n\n\ndef rectangle_measurements(data):\n    width, height = data\n    rectangle = Rectangle(width, height)\n    # Return [area, perimeter]\n    pass\n",
        "difficulty": "easy",
        "hint": "Area is width * height. Perimeter is 2 * (width + height).",
        "concepts": ["python.oop"],
        "tests": [("[4, 3]", "[12, 14]", False, "Area 12, perimeter 14"), ("[5, 5]", "[25, 20]", False, "Square"), ("[2.5, 4]", "[10.0, 13.0]", True, "Hidden test with float")],
        "solution": "class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        return self.width * self.height\n\n    def perimeter(self):\n        return 2 * (self.width + self.height)\n\n\ndef rectangle_measurements(data):\n    width, height = data\n    rectangle = Rectangle(width, height)\n    return [rectangle.area(), rectangle.perimeter()]\n",
        "wrong_code": "class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        return self.width + self.height\n\n    def perimeter(self):\n        return 2 * (self.width + self.height)\n\n\ndef rectangle_measurements(data):\n    width, height = data\n    rectangle = Rectangle(width, height)\n    return [rectangle.area(), rectangle.perimeter()]\n",
    },
    {
        "title": "Two separate baskets",
        "lesson_sort_order": 2,
        "prompt": "Define a `Basket` class where each basket has its OWN `items` list, created in `__init__`, plus an `add(self, item)` method. `two_baskets(data)` receives `[first_item, second_item]`, adds the first item to basket one and the second item to basket two, and returns `[basket_one.items, basket_two.items]`. Beware the shared class-attribute list trap.",
        "starter_code": "class Basket:\n    def __init__(self):\n        # Each basket needs its own list\n        pass\n\n    def add(self, item):\n        pass\n\n\ndef two_baskets(data):\n    first_item, second_item = data\n    basket_one = Basket()\n    basket_two = Basket()\n    # Add one item to each basket and return both lists\n    pass\n",
        "difficulty": "medium",
        "hint": "Write self.items = [] inside __init__. A list defined on the class itself is shared by every basket.",
        "concepts": ["python.oop"],
        "tests": [("['apple', 'banana']", "[['apple'], ['banana']]", False, "Each basket keeps only its own item"), ("['pen', 'book']", "[['pen'], ['book']]", True, "Hidden test")],
        "solution": "class Basket:\n    def __init__(self):\n        self.items = []\n\n    def add(self, item):\n        self.items.append(item)\n\n\ndef two_baskets(data):\n    first_item, second_item = data\n    basket_one = Basket()\n    basket_two = Basket()\n    basket_one.add(first_item)\n    basket_two.add(second_item)\n    return [basket_one.items, basket_two.items]\n",
        "wrong_code": "class Basket:\n    items = []\n\n    def add(self, item):\n        self.items.append(item)\n\n\ndef two_baskets(data):\n    first_item, second_item = data\n    basket_one = Basket()\n    basket_two = Basket()\n    basket_one.add(first_item)\n    basket_two.add(second_item)\n    return [basket_one.items, basket_two.items]\n",
    },
    {
        "title": "Product label",
        "lesson_sort_order": 2,
        "prompt": "Define a `Product` class with `name` and `price`, and a `__str__(self)` method returning text like `Pen - 10.00` (price with two decimals). `product_label(data)` receives `[name, price]` and returns `str(product)`.",
        "starter_code": "class Product:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\n\n    def __str__(self):\n        # Return the label text; do not print\n        pass\n\n\ndef product_label(data):\n    name, price = data\n    return str(Product(name, price))\n",
        "difficulty": "easy",
        "hint": "Return an f-string: f\"{self.name} - {self.price:.2f}\". __str__ must return a string.",
        "concepts": ["python.oop"],
        "tests": [("['Pen', 10]", "Pen - 10.00", False, "Two decimal places"), ("['Notebook', 49.5]", "Notebook - 49.50", True, "Hidden test")],
        "solution": "class Product:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\n\n    def __str__(self):\n        return f\"{self.name} - {self.price:.2f}\"\n\n\ndef product_label(data):\n    name, price = data\n    return str(Product(name, price))\n",
        "wrong_code": "class Product:\n    def __init__(self, name, price):\n        self.name = name\n        self.price = price\n\n    def __str__(self):\n        print(f\"{self.name} - {self.price:.2f}\")\n\n\ndef product_label(data):\n    name, price = data\n    return str(Product(name, price))\n",
    },
    {
        "title": "Count created objects",
        "lesson_sort_order": 2,
        "prompt": "Define a `Counter` class with a class attribute `total_created` starting at 0, increased by 1 in `__init__` for every new object. `count_created(count)` creates that many Counter objects and returns how many were created during this call.",
        "starter_code": "class Counter:\n    total_created = 0\n\n    def __init__(self):\n        # Increase the CLASS counter, not an instance copy\n        pass\n\n\ndef count_created(count):\n    start = Counter.total_created\n    for _ in range(count):\n        Counter()\n    # Return how many were created in this call\n    pass\n",
        "difficulty": "medium",
        "hint": "Inside __init__, write Counter.total_created += 1. Using self.total_created creates a per-object copy instead.",
        "concepts": ["python.oop"],
        "tests": [("3", "3", False, "Three objects created"), ("1", "1", False, "One object"), ("5", "5", True, "Hidden test")],
        "solution": "class Counter:\n    total_created = 0\n\n    def __init__(self):\n        Counter.total_created += 1\n\n\ndef count_created(count):\n    start = Counter.total_created\n    for _ in range(count):\n        Counter()\n    return Counter.total_created - start\n",
        "wrong_code": "class Counter:\n    total_created = 0\n\n    def __init__(self):\n        self.total_created = 1\n\n\ndef count_created(count):\n    counters = [Counter() for _ in range(count)]\n    return counters[-1].total_created if counters else 0\n",
    },
    {
        "title": "Dog speaks",
        "lesson_sort_order": 3,
        "prompt": "Define an `Animal` class with `name` and a `speak(self)` method returning `f\"{self.name} makes a sound\"`. Define `Dog(Animal)` overriding `speak` to return `f\"{self.name} says Woof\"`. `dog_speaks(name)` returns the dog's speak() result.",
        "starter_code": "class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def speak(self):\n        return f\"{self.name} makes a sound\"\n\n\nclass Dog(Animal):\n    # Override speak here\n    pass\n\n\ndef dog_speaks(name):\n    return Dog(name).speak()\n",
        "difficulty": "easy",
        "hint": "Define speak again inside Dog with exactly the same name; Python then uses the child's version.",
        "concepts": ["python.inheritance", "python.oop"],
        "tests": [("'Bruno'", "Bruno says Woof", False, "Child version wins"), ("'Rocky'", "Rocky says Woof", True, "Hidden test")],
        "solution": "class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def speak(self):\n        return f\"{self.name} makes a sound\"\n\n\nclass Dog(Animal):\n    def speak(self):\n        return f\"{self.name} says Woof\"\n\n\ndef dog_speaks(name):\n    return Dog(name).speak()\n",
        "wrong_code": "class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def speak(self):\n        return f\"{self.name} makes a sound\"\n\n\nclass Dog(Animal):\n    def speek(self):\n        return f\"{self.name} says Woof\"\n\n\ndef dog_speaks(name):\n    return Dog(name).speak()\n",
    },
    {
        "title": "Manager total pay",
        "lesson_sort_order": 3,
        "prompt": "Define `Employee` with `name` and `salary`. Define `Manager(Employee)` whose `__init__(self, name, salary, bonus)` calls `super().__init__(name, salary)` and stores `bonus`, plus a `describe(self)` method returning text like `Asha earns 60000` (salary + bonus). `manager_pay(data)` receives `[name, salary, bonus]` and returns describe().",
        "starter_code": "class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\n\nclass Manager(Employee):\n    def __init__(self, name, salary, bonus):\n        # Call super().__init__ first, then store bonus\n        pass\n\n    def describe(self):\n        pass\n\n\ndef manager_pay(data):\n    name, salary, bonus = data\n    return Manager(name, salary, bonus).describe()\n",
        "difficulty": "medium",
        "hint": "Without super().__init__(name, salary), self.name and self.salary are never stored and describe() crashes.",
        "concepts": ["python.inheritance", "python.oop"],
        "tests": [("['Asha', 50000, 10000]", "Asha earns 60000", False, "Salary plus bonus"), ("['Ravi', 40000, 0]", "Ravi earns 40000", True, "Hidden test: zero bonus")],
        "solution": "class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\n\nclass Manager(Employee):\n    def __init__(self, name, salary, bonus):\n        super().__init__(name, salary)\n        self.bonus = bonus\n\n    def describe(self):\n        return f\"{self.name} earns {self.salary + self.bonus}\"\n\n\ndef manager_pay(data):\n    name, salary, bonus = data\n    return Manager(name, salary, bonus).describe()\n",
        "wrong_code": "class Employee:\n    def __init__(self, name, salary):\n        self.name = name\n        self.salary = salary\n\n\nclass Manager(Employee):\n    def __init__(self, name, salary, bonus):\n        self.bonus = bonus\n\n    def describe(self):\n        return f\"{self.name} earns {self.salary + self.bonus}\"\n\n\ndef manager_pay(data):\n    name, salary, bonus = data\n    return Manager(name, salary, bonus).describe()\n",
    },
    {
        "title": "Circle area",
        "lesson_sort_order": 3,
        "prompt": "Define `Shape` with an `area(self)` method returning 0. Define `Circle(Shape)` storing `radius` and overriding `area` to return pi * radius * radius using `math.pi`. `circle_area(radius)` returns the area rounded to 2 decimals.",
        "starter_code": "import math\n\n\nclass Shape:\n    def area(self):\n        return 0\n\n\nclass Circle(Shape):\n    def __init__(self, radius):\n        self.radius = radius\n\n    def area(self):\n        # Use math.pi and radius (not diameter)\n        pass\n\n\ndef circle_area(radius):\n    return round(Circle(radius).area(), 2)\n",
        "difficulty": "easy",
        "hint": "Area uses radius squared: math.pi * self.radius * self.radius. Diameter is 2 * radius — do not square that.",
        "concepts": ["python.inheritance", "python.modules"],
        "tests": [("10", "314.16", False, "pi * 100 rounded"), ("1", "3.14", False, "Unit circle"), ("0", "0.0", True, "Hidden test: zero radius")],
        "solution": "import math\n\n\nclass Shape:\n    def area(self):\n        return 0\n\n\nclass Circle(Shape):\n    def __init__(self, radius):\n        self.radius = radius\n\n    def area(self):\n        return math.pi * self.radius * self.radius\n\n\ndef circle_area(radius):\n    return round(Circle(radius).area(), 2)\n",
        "wrong_code": "import math\n\n\nclass Shape:\n    def area(self):\n        return 0\n\n\nclass Circle(Shape):\n    def __init__(self, radius):\n        self.radius = radius\n\n    def area(self):\n        return math.pi * (2 * self.radius) ** 2\n\n\ndef circle_area(radius):\n    return round(Circle(radius).area(), 2)\n",
    },
    {
        "title": "Equal points",
        "lesson_sort_order": 4,
        "prompt": "Define a `@dataclass` class `Point` with fields `x: int` and `y: int`. `points_equal(data)` receives `[[x1, y1], [x2, y2]]`, builds two Points and returns whether they are equal. Dataclass equality compares field values; a plain class would compare identity.",
        "starter_code": "from dataclasses import dataclass\n\n\n@dataclass\nclass Point:\n    # Declare x and y fields with type hints\n    pass\n\n\ndef points_equal(data):\n    first, second = data\n    return Point(first[0], first[1]) == Point(second[0], second[1])\n",
        "difficulty": "easy",
        "hint": "Inside the dataclass write x: int and y: int. The decorator generates __init__ and __eq__ for you.",
        "concepts": ["python.dataclasses", "python.type_hints"],
        "tests": [("[[1, 2], [1, 2]]", "True", False, "Same fields are equal"), ("[[1, 2], [2, 1]]", "False", False, "Different fields"), ("[[0, 0], [0, 0]]", "True", True, "Hidden test")],
        "solution": "from dataclasses import dataclass\n\n\n@dataclass\nclass Point:\n    x: int\n    y: int\n\n\ndef points_equal(data):\n    first, second = data\n    return Point(first[0], first[1]) == Point(second[0], second[1])\n",
        "wrong_code": "class Point:\n    def __init__(self, x, y):\n        self.x = x\n        self.y = y\n\n\ndef points_equal(data):\n    first, second = data\n    return Point(first[0], first[1]) == Point(second[0], second[1])\n",
    },
    {
        "title": "Team members",
        "lesson_sort_order": 4,
        "prompt": "Define a `@dataclass` class `Team` with `name: str` and `members` defaulting to a NEW empty list per team using `field(default_factory=list)`. `team_members(data)` receives `[team_name, member]`, creates two teams, adds the member only to the first, and returns `[first.members, second.members]`.",
        "starter_code": "from dataclasses import dataclass, field\n\n\n@dataclass\nclass Team:\n    name: str\n    # members must use field(default_factory=list)\n    pass\n\n\ndef team_members(data):\n    team_name, member = data\n    first = Team(team_name)\n    second = Team(\"Other\")\n    first.members.append(member)\n    return [first.members, second.members]\n",
        "difficulty": "medium",
        "hint": "Write members: list = field(default_factory=list). A plain = [] default is refused by dataclasses and would be shared anyway.",
        "concepts": ["python.dataclasses", "python.oop"],
        "tests": [("['Red', 'Asha']", "[['Asha'], []]", False, "Second team stays empty"), ("['Blue', 'Ravi']", "[['Ravi'], []]", True, "Hidden test")],
        "solution": "from dataclasses import dataclass, field\n\n\n@dataclass\nclass Team:\n    name: str\n    members: list = field(default_factory=list)\n\n\ndef team_members(data):\n    team_name, member = data\n    first = Team(team_name)\n    second = Team(\"Other\")\n    first.members.append(member)\n    return [first.members, second.members]\n",
        "wrong_code": "from dataclasses import dataclass\n\n\n@dataclass\nclass Team:\n    name: str\n    members: list = []\n\n\ndef team_members(data):\n    team_name, member = data\n    first = Team(team_name)\n    second = Team(\"Other\")\n    first.members.append(member)\n    return [first.members, second.members]\n",
    },
    {
        "title": "Module-style greeting",
        "lesson_sort_order": 5,
        "prompt": "Write module-style code: a helper `greet(name)` returning `Hello, {name}!`, an exercise function `module_greeting(name)` that returns `greet(name)`, and demo code under `if __name__ == \"__main__\":` that prints a greeting. Importing your code must not print or return None.",
        "starter_code": "def greet(name):\n    # Return the greeting text\n    pass\n\n\ndef module_greeting(name):\n    # Return greet(name)\n    pass\n\n\nif __name__ == \"__main__\":\n    print(greet(\"Dushyant\"))\n",
        "difficulty": "easy",
        "hint": "The guard means demo code runs only when the file is executed directly, not when imported. Both functions return text.",
        "concepts": ["python.modules", "python.functions"],
        "tests": [("'Dushyant'", "Hello, Dushyant!", False, "Returned greeting"), ("'Asha'", "Hello, Asha!", True, "Hidden test")],
        "solution": "def greet(name):\n    return f\"Hello, {name}!\"\n\n\ndef module_greeting(name):\n    return greet(name)\n\n\nif __name__ == \"__main__\":\n    print(greet(\"Dushyant\"))\n",
        "wrong_code": "def greet(name):\n    print(f\"Hello, {name}!\")\n\n\ndef module_greeting(name):\n    greet(name)\n\n\nprint(greet(\"Dushyant\"))\n",
    },
    {
        "title": "Average with statistics",
        "lesson_sort_order": 5,
        "prompt": "Use the standard library: `import statistics` and write `average_marks(marks)` returning `statistics.mean(marks)` rounded to 2 decimals. Do not return the median.",
        "starter_code": "import statistics\n\n\ndef average_marks(marks):\n    # Return the mean rounded to 2 decimals\n    pass\n",
        "difficulty": "easy",
        "hint": "statistics.mean gives the average. statistics.median gives the middle value — a different answer.",
        "concepts": ["python.modules", "python.lists"],
        "tests": [("[10, 20, 60]", "30.0", False, "Mean is 30, median would be 20"), ("[5, 15]", "10.0", False, "Two values"), ("[1, 2, 9]", "4.0", True, "Hidden test")],
        "solution": "import statistics\n\n\ndef average_marks(marks):\n    return round(statistics.mean(marks), 2)\n",
        "wrong_code": "import statistics\n\n\ndef average_marks(marks):\n    return round(statistics.median(marks), 2)\n",
    },
    {
        "title": "Parse age safely",
        "lesson_sort_order": 6,
        "prompt": "Write `parse_age(text)` that returns `int(text)` when the text is a valid whole number, and returns -1 when it is not. Catch `ValueError` specifically; do not swallow every exception into a fake answer like 0.",
        "starter_code": "def parse_age(text):\n    try:\n        # Convert text to int\n        pass\n    except ValueError:\n        # Return the agreed error value\n        pass\n",
        "difficulty": "easy",
        "hint": "try: return int(text) except ValueError: return -1. Zero is a real age, so it cannot be the error value.",
        "concepts": ["python.exceptions", "python.types"],
        "tests": [("'27'", "27", False, "Valid age text"), ("'abc'", "-1", False, "Invalid text gives -1"), ("''", "-1", True, "Hidden test: empty text"), ("'0'", "0", True, "Hidden test: zero is valid")],
        "solution": "def parse_age(text):\n    try:\n        return int(text)\n    except ValueError:\n        return -1\n",
        "wrong_code": "def parse_age(text):\n    try:\n        return int(text)\n    except Exception:\n        return 0\n",
    },
    {
        "title": "Withdraw with custom error",
        "lesson_sort_order": 6,
        "prompt": "Define `class InsufficientFundsError(Exception)`. Define `BankAccount` with a private `_balance` and `withdraw(self, amount)` that raises InsufficientFundsError when amount is more than the balance, otherwise deducts and returns the new balance. `withdraw_money(data)` receives `[balance, amount]`, catches InsufficientFundsError and returns the text `insufficient funds` in that case.",
        "starter_code": "class InsufficientFundsError(Exception):\n    pass\n\n\nclass BankAccount:\n    def __init__(self, balance):\n        self._balance = balance\n\n    def withdraw(self, amount):\n        # Raise InsufficientFundsError if amount > balance\n        pass\n\n\ndef withdraw_money(data):\n    balance, amount = data\n    account = BankAccount(balance)\n    try:\n        return account.withdraw(amount)\n    except InsufficientFundsError:\n        return \"insufficient funds\"\n",
        "difficulty": "medium",
        "hint": "In withdraw: if amount > self._balance: raise InsufficientFundsError(...). Otherwise deduct and return self._balance.",
        "concepts": ["python.exceptions", "python.oop"],
        "tests": [("[500, 200]", "300", False, "Normal withdrawal"), ("[500, 700]", "insufficient funds", False, "Custom error caught"), ("[100, 100]", "0", True, "Hidden test: exact balance")],
        "solution": "class InsufficientFundsError(Exception):\n    pass\n\n\nclass BankAccount:\n    def __init__(self, balance):\n        self._balance = balance\n\n    def withdraw(self, amount):\n        if amount > self._balance:\n            raise InsufficientFundsError(\"insufficient funds\")\n        self._balance -= amount\n        return self._balance\n\n\ndef withdraw_money(data):\n    balance, amount = data\n    account = BankAccount(balance)\n    try:\n        return account.withdraw(amount)\n    except InsufficientFundsError:\n        return \"insufficient funds\"\n",
        "wrong_code": "class InsufficientFundsError(Exception):\n    pass\n\n\nclass BankAccount:\n    def __init__(self, balance):\n        self._balance = balance\n\n    def withdraw(self, amount):\n        self._balance -= amount\n        return self._balance\n\n\ndef withdraw_money(data):\n    balance, amount = data\n    account = BankAccount(balance)\n    try:\n        return account.withdraw(amount)\n    except InsufficientFundsError:\n        return \"insufficient funds\"\n",
    },
    {
        "title": "Divide with finally",
        "lesson_sort_order": 6,
        "prompt": "Write `divide_safely(data)` receiving `[a, b]`. Return `[a / b, \"done\"]` on success and `[\"error\", \"done\"]` when b is zero. Use try/except/else/finally structure, and never return from the finally block.",
        "starter_code": "def divide_safely(data):\n    a, b = data\n    result = \"error\"\n    status = \"pending\"\n    try:\n        # Divide a by b into result\n        pass\n    except ZeroDivisionError:\n        result = \"error\"\n    finally:\n        # Set status here; do not return from finally\n        pass\n    return [result, status]\n",
        "difficulty": "medium",
        "hint": "Set result in try/except, set status = \"done\" in finally, and return after the whole block. A return inside finally overrides everything.",
        "concepts": ["python.exceptions"],
        "tests": [("[10, 2]", "[5.0, 'done']", False, "Normal division"), ("[10, 0]", "['error', 'done']", False, "Zero division handled"), ("[7, 2]", "[3.5, 'done']", True, "Hidden test")],
        "solution": "def divide_safely(data):\n    a, b = data\n    result = \"error\"\n    status = \"pending\"\n    try:\n        result = a / b\n    except ZeroDivisionError:\n        result = \"error\"\n    finally:\n        status = \"done\"\n    return [result, status]\n",
        "wrong_code": "def divide_safely(data):\n    a, b = data\n    try:\n        return [a / b, \"done\"]\n    except ZeroDivisionError:\n        return [\"error\", \"done\"]\n    finally:\n        return \"done\"\n",
    },
    {
        "title": "Total price from text",
        "lesson_sort_order": 7,
        "prompt": "Prices arrive from user input as text, like `[\"10\", \"20.5\"]`. Write `total_price(prices: list[str]) -> float` with a one-line docstring, converting each price with `float()` and returning the total rounded to 2 decimals. Type hints describe data; they do not convert it.",
        "starter_code": "def total_price(prices: list[str]) -> float:\n    \"\"\"Return the total of text prices as a float.\"\"\"\n    # Convert each price before adding\n    pass\n",
        "difficulty": "easy",
        "hint": "sum(float(price) for price in prices), then round(..., 2). Adding the strings directly crashes.",
        "concepts": ["python.type_hints", "python.clean_functions", "python.types"],
        "tests": [("['10', '20.5']", "30.5", False, "Convert then add"), ("[]", "0.0", False, "Empty list"), ("['99.99', '0.01']", "100.0", True, "Hidden test")],
        "solution": "def total_price(prices: list[str]) -> float:\n    \"\"\"Return the total of text prices as a float.\"\"\"\n    return round(sum(float(price) for price in prices), 2)\n",
        "wrong_code": "def total_price(prices: list[float]) -> float:\n    \"\"\"Return the total of prices as a float.\"\"\"\n    return round(sum(prices), 2)\n",
    },
    {
        "title": "Sorted without mutating",
        "lesson_sort_order": 7,
        "prompt": "Write a pure function `sorted_without_mutating(numbers: list[int]) -> list` that returns `[sorted_numbers, original_numbers]`, where the original list order is unchanged. Do not use `numbers.sort()`, which mutates the caller's list.",
        "starter_code": "def sorted_without_mutating(numbers: list[int]) -> list:\n    \"\"\"Return [sorted copy, original] without changing the input.\"\"\"\n    # sorted() returns a new list; .sort() mutates in place\n    pass\n",
        "difficulty": "easy",
        "hint": "Return [sorted(numbers), numbers]. sorted() builds a new list and leaves the original alone.",
        "concepts": ["python.clean_functions", "python.type_hints", "python.lists"],
        "tests": [("[3, 1, 2]", "[[1, 2, 3], [3, 1, 2]]", False, "Original order preserved"), ("[2, 2, 1]", "[[1, 2, 2], [2, 2, 1]]", False, "Duplicates kept"), ("[5, 4]", "[[4, 5], [5, 4]]", True, "Hidden test")],
        "solution": "def sorted_without_mutating(numbers: list[int]) -> list:\n    \"\"\"Return [sorted copy, original] without changing the input.\"\"\"\n    return [sorted(numbers), numbers]\n",
        "wrong_code": "def sorted_without_mutating(numbers: list[int]) -> list:\n    \"\"\"Return [sorted copy, original] without changing the input.\"\"\"\n    numbers.sort()\n    return [numbers, numbers]\n",
    },
    {
        "title": "Format a log line",
        "lesson_sort_order": 8,
        "prompt": "Use the `logging` module. `format_log_line(data)` receives `[level, message]` like `[\"warning\", \"disk low\"]` and returns the formatted record text `WARNING: disk low`. Capture the record with a handler writing to `io.StringIO`, using formatter `\"%(levelname)s: %(message)s\"`. Do not just return the message.",
        "starter_code": "import io\nimport logging\n\n\ndef format_log_line(data):\n    level, message = data\n    stream = io.StringIO()\n    handler = logging.StreamHandler(stream)\n    handler.setFormatter(logging.Formatter(\"%(levelname)s: %(message)s\"))\n    logger = logging.getLogger(\"exercise\")\n    logger.handlers = [handler]\n    logger.setLevel(logging.DEBUG)\n    logger.propagate = False\n    # Log at the requested level, then return stream text stripped\n    pass\n",
        "difficulty": "hard",
        "hint": "Call the matching logger method: getattr(logger, level.lower())(message). Then return stream.getvalue().strip().",
        "concepts": ["python.logging", "python.modules"],
        "tests": [("['warning', 'disk low']", "WARNING: disk low", False, "Warning level formatted"), ("['info', 'started']", "INFO: started", False, "Info level"), ("['error', 'failed']", "ERROR: failed", True, "Hidden test")],
        "solution": "import io\nimport logging\n\n\ndef format_log_line(data):\n    level, message = data\n    stream = io.StringIO()\n    handler = logging.StreamHandler(stream)\n    handler.setFormatter(logging.Formatter(\"%(levelname)s: %(message)s\"))\n    logger = logging.getLogger(\"exercise\")\n    logger.handlers = [handler]\n    logger.setLevel(logging.DEBUG)\n    logger.propagate = False\n    getattr(logger, level.lower())(message)\n    handler.flush()\n    return stream.getvalue().strip()\n",
        "wrong_code": "import io\nimport logging\n\n\ndef format_log_line(data):\n    level, message = data\n    print(message)\n    return message\n",
    },
    {
        "title": "Command dispatcher",
        "lesson_sort_order": 8,
        "prompt": "Build the heart of a CLI tool. `run_command(data)` receives a dict like `{\"command\": \"add\", \"values\": [1, 2, 3]}`. Support `add` (sum of values) and `multiply` (product of values, 1 for an empty list). For any other command return the text `unknown command` instead of guessing.",
        "starter_code": "def add_values(values):\n    return sum(values)\n\n\ndef multiply_values(values):\n    result = 1\n    for value in values:\n        result *= value\n    return result\n\n\ndef run_command(data):\n    command = data[\"command\"]\n    values = data[\"values\"]\n    # Dispatch to the matching function; unknown -> \"unknown command\"\n    pass\n",
        "difficulty": "medium",
        "hint": "Use a dict mapping command names to functions, then look up the command and handle a missing key politely.",
        "concepts": ["python.clean_functions", "python.dictionaries", "python.exceptions"],
        "tests": [("{'command': 'add', 'values': [1, 2, 3]}", "6", False, "Add command"), ("{'command': 'multiply', 'values': [2, 3, 4]}", "24", False, "Multiply command"), ("{'command': 'dance', 'values': [1]}", "unknown command", False, "Unknown command handled"), ("{'command': 'multiply', 'values': []}", "1", True, "Hidden test: empty product")],
        "solution": "def add_values(values):\n    return sum(values)\n\n\ndef multiply_values(values):\n    result = 1\n    for value in values:\n        result *= value\n    return result\n\n\ndef run_command(data):\n    commands = {\"add\": add_values, \"multiply\": multiply_values}\n    handler = commands.get(data[\"command\"])\n    if handler is None:\n        return \"unknown command\"\n    return handler(data[\"values\"])\n",
        "wrong_code": "def add_values(values):\n    return sum(values)\n\n\ndef multiply_values(values):\n    result = 1\n    for value in values:\n        result *= value\n    return result\n\n\ndef run_command(data):\n    if data[\"command\"] == \"add\":\n        return add_values(data[\"values\"])\n    return multiply_values(data[\"values\"])\n",
    },
]
