"""Week 1 core-Python seed content for Dushyant's AI path.

This module is data only. The seed management command writes it into the
database, so lessons and exercises stay dynamic: another path can ship its
own seed module without changing Angular screens.

Exercise test format matches the code runner: ``input_data`` is a Python
literal for the single function argument and ``expected_output`` is a
Python literal (or a plain string). ``solution`` and ``wrong_code`` are
never stored in the database or sent to the frontend; tests use them to
prove that a correct solution passes and a common wrong solution fails.
"""

CONCEPTS = [
    ("python.variables", "Python variables", "Storing values in named variables and reassigning them."),
    ("python.types", "Python data types", "str, int, float, bool and None, and converting between them."),
    ("python.input_output", "Input and output", "print(), f-strings and why input() always returns a string."),
    ("python.conditions", "Python conditions", "if / elif / else, comparisons and boolean logic."),
    ("python.loops", "Python loops", "for and while loops, range(), break and continue."),
    ("python.functions", "Python functions", "def, parameters, arguments and return values."),
    ("python.strings", "Python strings", "Indexing, slicing and common string methods."),
    ("python.lists", "Python lists", "Ordered collections: indexing, append, loops and comprehensions."),
    ("python.tuples_sets", "Tuples and sets", "Immutable tuples and unique-value sets."),
    ("python.dictionaries", "Python dictionaries", "Key-value pairs, .get(), keys, values and items."),
    ("python.debugging", "Debugging Python", "Reading errors and separating syntax, runtime and logic errors."),
    ("python.json", "JSON in Python", "JSON objects map to Python dictionaries and lists."),
    ("python.exceptions", "Python exceptions", "Errors that happen while code runs, and safe access patterns."),
]

LESSONS = [
    {
        "sort_order": 1,
        "title": "Week 1 Day 1: Variables, Types and Input/Output",
        "summary": "Store values, know their types, convert input text to numbers, and print clear output.",
        "estimated_minutes": 60,
        "concepts": ["python.variables", "python.types", "python.input_output"],
        "content_markdown": """# Week 1 Day 1: Variables, Types and Input/Output

## Goal
By the end of this lesson you can store values in variables, say what type each value is, convert text input into a number, and print a clear message. Type every example yourself. Do not copy-paste.

## Variables store values
A variable is a name that points to a value. The `=` sign means assignment, not "equals" in maths.

```python
name = "Dushyant"
age = 27
price = 499.50
is_learning = True
result = None
```

## The five types you need now
- `str` — text, written with quotes: `"hello"`
- `int` — whole numbers: `27`
- `float` — decimal numbers: `499.50`
- `bool` — only `True` or `False`
- `None` — "no value yet"

Check a type with `type(age)`. Change a type with `int()`, `float()` and `str()`.

## Input is always text
`input()` always returns a string, even if the user types digits.

```python
age_text = input("Enter your age: ")   # user types 27, age_text is "27"
age = int(age_text)                    # now age is the number 27
print(age + 1)                         # 28
```

If you forget `int()`, then `age_text + 1` crashes because Python cannot add text and a number. In this app's practice exercises, the function receives the input value as its argument, so you practise the same conversion inside the function.

## Output with f-strings
An f-string puts values inside text. Put `f` before the quote and `{}` around the variable.

```python
name = "Dushyant"
print(f"Hello, {name}!")        # Hello, Dushyant!
print(f"Next year: {age + 1}")  # Next year: 28
```

## Common mistakes
- Using a variable before giving it a value: `print(total)` before `total = 0` gives a NameError.
- Forgetting quotes around text: `name = Dushyant` makes Python look for a variable called Dushyant.
- Adding text and numbers: `"27" + 1` is an error; `int("27") + 1` is 28.
- Using `=` when you mean compare. Comparing is `==`, which you will use in the next lesson.

## Small task
In the practice section below, complete **Greet the user** and **Age next year**. Then say in your own words: why does `input()` need `int()` before maths?
""",
    },
    {
        "sort_order": 2,
        "title": "Week 1: Conditions with if, elif and else",
        "summary": "Make decisions in code with comparisons and boolean logic.",
        "estimated_minutes": 60,
        "concepts": ["python.conditions", "python.types"],
        "content_markdown": """# Conditions with if, elif and else

## Goal
Make your program choose different paths, like a grade calculator or a ticket price rule.

## Comparisons give True or False
- `==` equal, `!=` not equal
- `>` greater, `<` smaller, `>=` greater or equal, `<=` smaller or equal

```python
score = 72
print(score >= 40)   # True
print(score == 100)  # False
```

## if / elif / else
Python checks conditions from top to bottom and runs only the first matching block. Indentation (4 spaces) shows which lines belong to a block.

```python
score = 72
if score >= 90:
    grade = "A"
elif score >= 60:
    grade = "B"
elif score >= 40:
    grade = "C"
else:
    grade = "Fail"
print(grade)  # B
```

Order matters. If you check `score >= 40` first, a score of 95 would wrongly get "C". Always check the strictest condition first.

## and / or / not
- `and`: both sides must be True.
- `or`: at least one side must be True.
- `not`: flips True to False.

```python
age = 20
has_id = True
if age >= 18 and has_id:
    print("Entry allowed")
```

## Common mistakes
- Writing `if score = 40:` — assignment instead of comparison. Use `==`.
- Forgetting the colon `:` at the end of the if line.
- Wrong indentation: lines inside the block must line up.
- Boundary errors: "60 or more is B" means `>= 60`, not `> 60`. Hidden tests love boundaries.

## Small task
Complete **Grade label** and **Ticket price** in practice. Before submitting, test the boundary values yourself: 90, 89, 60, 40, 39.
""",
    },
    {
        "sort_order": 3,
        "title": "Week 1: Loops — Repeat Without Copying",
        "summary": "Use for and while loops to process lists and repeat work safely.",
        "estimated_minutes": 75,
        "concepts": ["python.loops", "python.lists", "python.conditions"],
        "content_markdown": """# Loops — Repeat Without Copying

## Goal
Process every item in a list yourself, without built-in shortcuts, so the logic becomes automatic.

## The for loop
A `for` loop visits each item once.

```python
prices = [100, 250, 50]
total = 0
for price in prices:
    total = total + price
print(total)  # 400
```

`total = total + price` can be written shorter as `total += price`. The pattern "start at 0, add each item" is called an accumulator. You will use it everywhere, including ML data processing.

## range() for counting
```python
for i in range(5):
    print(i)        # 0, 1, 2, 3, 4

for i in range(1, 6):
    print(i)        # 1, 2, 3, 4, 5
```

`range(start, stop)` stops before `stop`.

## Counting with a condition inside
```python
numbers = [3, 8, 5, 10]
even_count = 0
for number in numbers:
    if number % 2 == 0:
        even_count += 1
print(even_count)  # 2
```

`%` gives the remainder. `number % 2 == 0` means "number is even".

## The while loop
Use `while` when you do not know how many repeats you need. Something inside must change, or the loop never ends.

```python
count = 3
while count > 0:
    print(count)
    count -= 1
```

## break and continue
- `break` stops the loop completely.
- `continue` skips to the next item.

## Common mistakes
- Forgetting to update the accumulator, so the answer stays 0.
- Returning inside the loop: `return total` indented inside the `for` block exits after the first item. This is a logic error, not a syntax error.
- Infinite while loop: the condition never becomes False.
- Off-by-one with range: `range(5)` gives 5 numbers but the last is 4.

## Small task
Complete **Sum a list of numbers** without using `sum()`, then **Count even numbers**. Explain aloud where the accumulator starts and why.
""",
    },
    {
        "sort_order": 4,
        "title": "Week 1: Functions and Return Values",
        "summary": "Package logic into reusable functions that take input and return output.",
        "estimated_minutes": 75,
        "concepts": ["python.functions", "python.conditions", "python.loops"],
        "content_markdown": """# Functions and Return Values

## Goal
Write a function that takes input, does one clear job, and returns the answer. Every practice exercise in this app is a function, and real AI code is built from functions too.

## Anatomy of a function
```python
def rectangle_area(width, height):
    area = width * height
    return area

result = rectangle_area(5, 3)
print(result)  # 15
```

- `def` starts the function. `width` and `height` are parameters.
- Calling `rectangle_area(5, 3)` passes arguments.
- `return` sends the answer back to the caller and exits the function.

## return is not print
`print()` only shows text on screen. `return` gives the value to the rest of the program. Tests in this app check the returned value, so printing the right answer but returning nothing (`None`) fails.

```python
def double(number):
    print(number * 2)   # shows it, returns None

def double(number):
    return number * 2   # correct for reuse and testing
```

## Early return for special cases
Handle empty or invalid input first, then the main logic stays clean.

```python
def largest(numbers):
    if not numbers:
        return None
    biggest = numbers[0]
    for number in numbers:
        if number > biggest:
            biggest = number
    return biggest
```

`if not numbers:` is True when the list is empty.

## One argument in this app's exercises
The code runner calls your function with one argument. When a task needs two values, they arrive together, for example a list `[5, 3]` for width and height. Unpack them: `width, height = dimensions`.

## Common mistakes
- Forgetting `return`, so the function returns `None`.
- Returning too early inside a loop.
- Using a variable from outside instead of the parameter.
- Naming the function differently from the prompt. The checker calls the exact name in the starter code.

## Small task
Complete **Find the largest number** without `max()`, then **Rectangle area**. Say what your function returns for an empty list and why.
""",
    },
    {
        "sort_order": 5,
        "title": "Week 1: Strings — Text Processing Basics",
        "summary": "Clean, slice, search and transform text with string methods.",
        "estimated_minutes": 60,
        "concepts": ["python.strings", "python.loops", "python.conditions"],
        "content_markdown": """# Strings — Text Processing Basics

## Goal
Clean and inspect text. This matters later for PDF text, prompts and API responses, which are all strings.

## Indexing and slicing
Each character has a position starting at 0. Negative positions count from the end.

```python
word = "python"
print(word[0])    # p
print(word[-1])   # n
print(word[0:3])  # pyt
print(word[::-1]) # nohtyp  (reversed)
print(len(word))  # 6
```

## Useful methods
```python
name = "  dushyant kumar  "
print(name.strip())        # "dushyant kumar"  removes outer spaces
print(name.strip().title())# "Dushyant Kumar"
print("AI is AI".lower())  # "ai is ai"
print("a,b,c".split(","))  # ["a", "b", "c"]
print(" ".join(["AI", "rocks"]))  # "AI rocks"
```

Methods return a new string; they do not change the original. `name.strip()` alone does nothing unless you store or return the result.

## Looping over characters
```python
count = 0
for letter in "banana":
    if letter == "a":
        count += 1
print(count)  # 3
```

Membership test: `if letter in "aeiou":` checks vowels in one line.

## Common mistakes
- Expecting `word[6]` to work for "python" — valid positions are 0 to 5. Index 6 raises IndexError.
- Forgetting that strings cannot be changed in place: `word[0] = "P"` is an error. Build a new string instead.
- Comparing text with different case: `"AI" == "ai"` is False. Convert with `.lower()` first.

## Small task
Complete **Clean a name**, **Count vowels** and **Reverse text**. Try them with empty text too — your code should not crash.
""",
    },
    {
        "sort_order": 6,
        "title": "Week 1: Lists, Tuples and Sets",
        "summary": "Store ordered data in lists, fixed data in tuples, and unique values in sets.",
        "estimated_minutes": 75,
        "concepts": ["python.lists", "python.tuples_sets", "python.loops"],
        "content_markdown": """# Lists, Tuples and Sets

## Goal
Choose the right collection: list for ordered items you may change, tuple for fixed pairs, set for unique values.

## Lists
```python
skills = ["python", "django"]
skills.append("angular")     # add at the end
print(skills[0])             # python
print(skills[-1])            # angular
print(len(skills))           # 3
print(skills[0:2])           # ["python", "django"]
```

Build a new list with a loop and `append` — the most common pattern in data code:

```python
numbers = [1, 2, 2, 3, 1]
unique = []
for number in numbers:
    if number not in unique:
        unique.append(number)
print(unique)  # [1, 2, 3]  order preserved
```

## Tuples
A tuple is like a list that cannot change. Use it for fixed pairs such as `(width, height)` or coordinates.

```python
point = (10, 20)
x, y = point
print(x, y)  # 10 20
```

## Sets
A set keeps only unique values and has no order.

```python
print(set([1, 2, 2, 3]))  # {1, 2, 3}
```

Careful: converting to a set loses the original order. When order matters, use the loop pattern above.

## List comprehensions (read them, then write loops first)
```python
squares = [n * n for n in [1, 2, 3]]  # [1, 4, 9]
```

This is the loop-and-append pattern in one line. Learn the loop first; comprehensions come free after that.

## Common mistakes
- Indexing an empty list: `items[0]` raises IndexError. Check `if items:` first.
- Mutating a list while looping over it. Build a new list instead.
- Using a set when order matters for the expected answer.

## Small task
Complete **Remove duplicates keeping order** and **First and last**. Test with an empty list and a one-item list.
""",
    },
    {
        "sort_order": 7,
        "title": "Week 1: Dictionaries — Key-Value Data",
        "summary": "Store labelled data, count with dictionaries, and access nested data safely.",
        "estimated_minutes": 75,
        "concepts": ["python.dictionaries", "python.strings", "python.json"],
        "content_markdown": """# Dictionaries — Key-Value Data

## Goal
Work with labelled data. API responses, JSON and model outputs are dictionaries, so this is core skill for your AI work.

## Basics
```python
student = {"name": "Dushyant", "age": 27, "city": "India"}
print(student["name"])        # Dushyant
student["age"] = 28           # update
student["skill"] = "Python"   # add new key
print(student.get("phone"))   # None, no crash
print(student.get("phone", "not given"))  # default value
```

`student["phone"]` raises KeyError when the key is missing. `.get()` returns `None` or your default instead. Safe access is a daily habit in API code.

## Looping over a dictionary
```python
marks = {"python": 80, "django": 70}
for subject, score in marks.items():
    print(subject, score)
print(sum(marks.values()))  # 150
```

- `.keys()` gives labels, `.values()` gives values, `.items()` gives pairs.

## Counting pattern
```python
counts = {}
for word in "ai is ai".split():
    counts[word] = counts.get(word, 0) + 1
print(counts)  # {"ai": 2, "is": 1}
```

Read it as: "old count, or 0 if this is the first time, plus one."

## Nested dictionaries (JSON shape)
```python
data = {"user": {"name": "Dushyant"}}
name = data.get("user", {}).get("name", "Unknown")
```

Each `.get(..., {})` protects the next step. This exact pattern reads real API and LLM JSON responses safely.

## Common mistakes
- Using a missing key with `[]` and crashing.
- Forgetting `.items()` and looping only over keys when you need values too.
- Expecting dictionary order to matter in answers — tests compare dictionaries by content, not order.

## Small task
Complete **Count words in a sentence**, **Total marks** and **Read JSON safely**. Explain the counting line in your own words.
""",
    },
    {
        "sort_order": 8,
        "title": "Week 1: Debugging — Syntax vs Logic Errors",
        "summary": "Read error messages calmly and fix the right kind of error.",
        "estimated_minutes": 60,
        "concepts": ["python.debugging", "python.functions", "python.conditions"],
        "content_markdown": """# Debugging — Syntax vs Logic Errors

## Goal
When code fails, first decide what kind of error it is. Each kind has a different fix. This app's feedback uses the same three names.

## 1. Syntax errors — Python cannot read the code
The grammar is wrong, so nothing runs. The message gives a line number.

```python
if score >= 40
    print("Pass")
# SyntaxError: expected ':'  (missing colon)
```

Fix: check colons, brackets, quotes and indentation near the reported line. The real mistake is sometimes on the line above.

## 2. Runtime errors — code crashes while running
The grammar is fine, but an operation is impossible for the actual data.

```python
marks = []
average = sum(marks) / len(marks)   # ZeroDivisionError
name = student["phone"]             # KeyError
first = items[0]                    # IndexError on empty list
```

Fix: guard the dangerous case first — empty list, zero divisor, missing key. Early return is your friend.

## 3. Logic errors — code runs but the answer is wrong
No crash, wrong result. Only tests and careful reading find these.

```python
def average(numbers):
    total = 0
    for number in numbers:
        total += number
        return total / len(numbers)   # BUG: return inside loop
```

This returns after the first number. The fix is indentation: `return` belongs after the loop. Other classic logic bugs: `>` instead of `>=`, checking conditions in the wrong order, forgetting to update a variable, printing instead of returning.

## Common mistakes
- Changing many lines at once, so you cannot tell which change fixed or broke the code.
- Ignoring the error message and guessing. The message usually names the problem.
- Testing only the happy path. Always try empty, zero and boundary inputs.
- Copying a full AI solution. Ask for a hint, then type the fix yourself.

## A calm debugging routine
1. Read the last line of the error first: error type and message.
2. Note the line number. Look at that line and the one above.
3. Reproduce with the smallest input, for example an empty list or one item.
4. Predict the answer by hand, then compare with what the code gives.
5. Change one thing at a time and re-run.

## Small task
Complete **Average marks safely** and **Safe divide**. For each, say which error kind the guard prevents, and invent one input that would crash without the guard.
""",
    },
]

EXERCISES = [
    {
        "title": "Greet the user",
        "lesson_sort_order": 1,
        "prompt": "Write `greet_user(name)` that returns a greeting like `Hello, Dushyant!` for the given name. Return the text; do not print it.",
        "starter_code": "def greet_user(name):\n    # Return the greeting text\n    pass\n",
        "difficulty": "easy",
        "hint": "Use an f-string: f\"Hello, {name}!\" and return it.",
        "concepts": ["python.variables", "python.input_output", "python.strings"],
        "tests": [("'Dushyant'", "Hello, Dushyant!", False, "Name goes inside the greeting"), ("'Asha'", "Hello, Asha!", True, "Hidden test")],
        "solution": "def greet_user(name):\n    return f\"Hello, {name}!\"\n",
        "wrong_code": "def greet_user(name):\n    print(f\"Hello, {name}!\")\n",
    },
    {
        "title": "Age next year",
        "lesson_sort_order": 1,
        "prompt": "Input from a user always arrives as text. Write `age_next_year(age_text)` that converts the text age to a number and returns the age next year. Example: '27' returns 28.",
        "starter_code": "def age_next_year(age_text):\n    # Convert the text to a number first\n    pass\n",
        "difficulty": "easy",
        "hint": "int(age_text) converts text to a whole number. Then add 1.",
        "concepts": ["python.types", "python.input_output", "python.variables"],
        "tests": [("'27'", "28", False, "Convert then add"), ("'0'", "1", False, "Zero is a valid age text"), ("'41'", "42", True, "Hidden test")],
        "solution": "def age_next_year(age_text):\n    return int(age_text) + 1\n",
        "wrong_code": "def age_next_year(age_text):\n    return age_text + '1'\n",
    },
    {
        "title": "Grade label",
        "lesson_sort_order": 2,
        "prompt": "Write `grade_label(score)` that returns 'A' for 90 or more, 'B' for 60 or more, 'C' for 40 or more, otherwise 'Fail'. Check the strictest condition first.",
        "starter_code": "def grade_label(score):\n    # Check 90 first, then 60, then 40\n    pass\n",
        "difficulty": "easy",
        "hint": "Use if/elif/else with >= so boundary scores like 90 and 60 are included.",
        "concepts": ["python.conditions"],
        "tests": [("95", "A", False, "90 or more is A"), ("60", "B", False, "Boundary: 60 is B"), ("39", "Fail", False, "Below 40 fails"), ("40", "C", True, "Hidden boundary test"), ("89", "B", True, "Hidden test")],
        "solution": "def grade_label(score):\n    if score >= 90:\n        return 'A'\n    elif score >= 60:\n        return 'B'\n    elif score >= 40:\n        return 'C'\n    else:\n        return 'Fail'\n",
        "wrong_code": "def grade_label(score):\n    if score > 90:\n        return 'A'\n    elif score > 60:\n        return 'B'\n    elif score > 40:\n        return 'C'\n    else:\n        return 'Fail'\n",
    },
    {
        "title": "Ticket price",
        "lesson_sort_order": 2,
        "prompt": "Write `ticket_price(age)` that returns 0 for age below 5, 100 for age 5 to 17, 200 for age 18 to 59, and 120 for age 60 or more.",
        "starter_code": "def ticket_price(age):\n    # Four age bands; check boundaries carefully\n    pass\n",
        "difficulty": "easy",
        "hint": "Order the checks from youngest to oldest, or use elif so each band is exact.",
        "concepts": ["python.conditions"],
        "tests": [("3", "0", False, "Below 5 is free"), ("17", "100", False, "Teen band"), ("18", "200", False, "Adult starts at 18"), ("60", "120", True, "Hidden boundary test"), ("59", "200", True, "Hidden test")],
        "solution": "def ticket_price(age):\n    if age < 5:\n        return 0\n    elif age <= 17:\n        return 100\n    elif age <= 59:\n        return 200\n    else:\n        return 120\n",
        "wrong_code": "def ticket_price(age):\n    if age < 5:\n        return 0\n    elif age < 17:\n        return 100\n    elif age < 59:\n        return 200\n    else:\n        return 120\n",
    },
    {
        "title": "Sum a list of numbers",
        "lesson_sort_order": 3,
        "prompt": "Write a function `sum_numbers(numbers)` that returns the sum of all numbers in the list. Do not use the built-in `sum()` function.",
        "starter_code": "def sum_numbers(numbers):\n    # Write your code here\n    pass\n",
        "difficulty": "easy",
        "hint": "Start total at 0, add each number in a for loop, return total after the loop.",
        "concepts": ["python.lists", "python.functions", "python.loops"],
        "tests": [("[1, 2, 3]", "6", False, "1 + 2 + 3 = 6"), ("[]", "0", False, "Empty list sum is 0"), ("[-2, 5, 10]", "13", True, "Hidden test")],
        "solution": "def sum_numbers(numbers):\n    total = 0\n    for number in numbers:\n        total += number\n    return total\n",
        "wrong_code": "def sum_numbers(numbers):\n    total = 0\n    for number in numbers:\n        total += number\n        return total\n",
    },
    {
        "title": "Count even numbers",
        "lesson_sort_order": 3,
        "prompt": "Write `count_even(numbers)` that returns how many numbers in the list are even. Zero counts as even.",
        "starter_code": "def count_even(numbers):\n    count = 0\n    # Loop and count\n    return count\n",
        "difficulty": "easy",
        "hint": "A number is even when number % 2 == 0. Increase count only then.",
        "concepts": ["python.loops", "python.conditions", "python.lists"],
        "tests": [("[1, 2, 3, 4]", "2", False, "2 and 4 are even"), ("[]", "0", False, "Empty list"), ("[0, 7, 10]", "2", True, "Hidden test: zero is even")],
        "solution": "def count_even(numbers):\n    count = 0\n    for number in numbers:\n        if number % 2 == 0:\n            count += 1\n    return count\n",
        "wrong_code": "def count_even(numbers):\n    count = 0\n    for number in numbers:\n        if number % 2 == 1:\n            count += 1\n    return count\n",
    },
    {
        "title": "Find the largest number",
        "lesson_sort_order": 4,
        "prompt": "Write `largest(numbers)` that returns the largest number without using `max()`. Return None for an empty list.",
        "starter_code": "def largest(numbers):\n    # Write your code here\n    pass\n",
        "difficulty": "easy",
        "hint": "Handle the empty list first. Then track the biggest value seen so far.",
        "concepts": ["python.lists", "python.conditions", "python.loops", "python.functions"],
        "tests": [("[3, 9, 4]", "9", False, "9 is largest"), ("[]", "None", False, "No largest value"), ("[-5, -2, -9]", "-2", True, "Hidden test: all negative")],
        "solution": "def largest(numbers):\n    if not numbers:\n        return None\n    biggest = numbers[0]\n    for number in numbers:\n        if number > biggest:\n            biggest = number\n    return biggest\n",
        "wrong_code": "def largest(numbers):\n    biggest = 0\n    for number in numbers:\n        if number > biggest:\n            biggest = number\n    return biggest\n",
    },
    {
        "title": "Rectangle area",
        "lesson_sort_order": 4,
        "prompt": "Write `rectangle_area(dimensions)` where dimensions is a list [width, height]. Return width multiplied by height.",
        "starter_code": "def rectangle_area(dimensions):\n    # Unpack width and height, then return the area\n    pass\n",
        "difficulty": "easy",
        "hint": "width, height = dimensions unpacks the list into two variables.",
        "concepts": ["python.functions", "python.lists", "python.variables"],
        "tests": [("[5, 3]", "15", False, "5 x 3 = 15"), ("[10, 2]", "20", False, "10 x 2 = 20"), ("[7, 7]", "49", True, "Hidden test")],
        "solution": "def rectangle_area(dimensions):\n    width, height = dimensions\n    return width * height\n",
        "wrong_code": "def rectangle_area(dimensions):\n    width, height = dimensions\n    return width + height\n",
    },
    {
        "title": "Clean a name",
        "lesson_sort_order": 5,
        "prompt": "Write `clean_name(name)` that removes spaces from both ends and returns the name in Title Case. Example: '  dushyant kumar ' returns 'Dushyant Kumar'.",
        "starter_code": "def clean_name(name):\n    # strip() then title()\n    pass\n",
        "difficulty": "easy",
        "hint": "Chain the methods: name.strip().title() and return the result.",
        "concepts": ["python.strings"],
        "tests": [("'  dushyant kumar '", "Dushyant Kumar", False, "Strip and title-case"), ("'asha'", "Asha", False, "Single name"), ("'  RAVI SHARMA'", "Ravi Sharma", True, "Hidden test")],
        "solution": "def clean_name(name):\n    return name.strip().title()\n",
        "wrong_code": "def clean_name(name):\n    return name.strip()\n",
    },
    {
        "title": "Count vowels",
        "lesson_sort_order": 5,
        "prompt": "Write `count_vowels(text)` that returns how many vowels (a, e, i, o, u) are in the text. Count both lower and upper case.",
        "starter_code": "def count_vowels(text):\n    count = 0\n    # Loop over letters\n    return count\n",
        "difficulty": "easy",
        "hint": "Convert text to lowercase first, then check if letter in 'aeiou'.",
        "concepts": ["python.strings", "python.loops", "python.conditions"],
        "tests": [("'banana'", "3", False, "Three a letters"), ("'AI'", "2", False, "Uppercase counts too"), ("'xyz'", "0", True, "Hidden test"), ("''", "0", True, "Hidden empty test")],
        "solution": "def count_vowels(text):\n    count = 0\n    for letter in text.lower():\n        if letter in 'aeiou':\n            count += 1\n    return count\n",
        "wrong_code": "def count_vowels(text):\n    count = 0\n    for letter in text:\n        if letter in 'aeiou':\n            count += 1\n    return count\n",
    },
    {
        "title": "Reverse text",
        "lesson_sort_order": 5,
        "prompt": "Write `reverse_text(text)` that returns the text reversed. Example: 'python' returns 'nohtyp'.",
        "starter_code": "def reverse_text(text):\n    # Slicing can reverse a string\n    pass\n",
        "difficulty": "easy",
        "hint": "text[::-1] reads the string backwards.",
        "concepts": ["python.strings"],
        "tests": [("'python'", "nohtyp", False, "Reversed word"), ("'AI'", "IA", False, "Two letters"), ("''", "", True, "Hidden empty test")],
        "solution": "def reverse_text(text):\n    return text[::-1]\n",
        "wrong_code": "def reverse_text(text):\n    return text[1:]\n",
    },
    {
        "title": "Remove duplicates keeping order",
        "lesson_sort_order": 6,
        "prompt": "Write `remove_duplicates(items)` that returns a new list with duplicates removed, keeping the first occurrence order. Example: [3, 1, 3, 2, 1] returns [3, 1, 2].",
        "starter_code": "def remove_duplicates(items):\n    result = []\n    # Append only if not already present\n    return result\n",
        "difficulty": "medium",
        "hint": "Loop and append when item not in result. A set would lose the order.",
        "concepts": ["python.lists", "python.loops", "python.tuples_sets"],
        "tests": [("[3, 1, 3, 2, 1]", "[3, 1, 2]", False, "First-occurrence order preserved"), ("[]", "[]", False, "Empty list"), ("['a', 'b', 'a']", "['a', 'b']", True, "Hidden test")],
        "solution": "def remove_duplicates(items):\n    result = []\n    for item in items:\n        if item not in result:\n            result.append(item)\n    return result\n",
        "wrong_code": "def remove_duplicates(items):\n    return list(set(items))\n",
    },
    {
        "title": "First and last",
        "lesson_sort_order": 6,
        "prompt": "Write `first_and_last(items)` that returns a list [first, last]. For an empty list return []. For one item, return [item, item].",
        "starter_code": "def first_and_last(items):\n    # Guard the empty list first\n    pass\n",
        "difficulty": "easy",
        "hint": "items[0] is first, items[-1] is last. Check empty before indexing.",
        "concepts": ["python.lists", "python.conditions"],
        "tests": [("[10, 20, 30]", "[10, 30]", False, "First and last"), ("[]", "[]", False, "Empty list must not crash"), ("[7]", "[7, 7]", True, "Hidden single-item test")],
        "solution": "def first_and_last(items):\n    if not items:\n        return []\n    return [items[0], items[-1]]\n",
        "wrong_code": "def first_and_last(items):\n    return [items[0], items[-1]]\n",
    },
    {
        "title": "Count words in a sentence",
        "lesson_sort_order": 7,
        "prompt": "Write `count_words(sentence)` that returns a dictionary of word counts. Convert words to lowercase.",
        "starter_code": "def count_words(sentence):\n    counts = {}\n    # Write your code here\n    return counts\n",
        "difficulty": "easy",
        "hint": "counts[word] = counts.get(word, 0) + 1 is the counting pattern.",
        "concepts": ["python.dictionaries", "python.strings", "python.loops"],
        "tests": [("'AI is AI'", "{'ai': 2, 'is': 1}", False, "Lowercase before counting"), ("''", "{}", True, "Hidden test")],
        "solution": "def count_words(sentence):\n    counts = {}\n    for word in sentence.lower().split():\n        counts[word] = counts.get(word, 0) + 1\n    return counts\n",
        "wrong_code": "def count_words(sentence):\n    counts = {}\n    for word in sentence.split():\n        counts[word] = counts.get(word, 0) + 1\n    return counts\n",
    },
    {
        "title": "Total marks",
        "lesson_sort_order": 7,
        "prompt": "Write `total_marks(marks)` where marks is a dictionary like {'python': 80, 'django': 70}. Return the sum of all values. Return 0 for an empty dictionary.",
        "starter_code": "def total_marks(marks):\n    total = 0\n    # Loop over marks.values()\n    return total\n",
        "difficulty": "easy",
        "hint": "marks.values() gives only the scores. Add them with an accumulator loop.",
        "concepts": ["python.dictionaries", "python.loops"],
        "tests": [("{'python': 80, 'django': 70}", "150", False, "80 + 70"), ("{}", "0", False, "Empty dictionary"), ("{'a': 5}", "5", True, "Hidden test")],
        "solution": "def total_marks(marks):\n    total = 0\n    for score in marks.values():\n        total += score\n    return total\n",
        "wrong_code": "def total_marks(marks):\n    return len(marks)\n",
    },
    {
        "title": "Read JSON safely",
        "lesson_sort_order": 7,
        "prompt": "Write `get_name(data)` that returns data['user']['name'] if present, otherwise returns 'Unknown'. Use safe dictionary access.",
        "starter_code": "def get_name(data):\n    # Write your code here\n    pass\n",
        "difficulty": "medium",
        "hint": "Chain .get(): data.get('user', {}).get('name', 'Unknown').",
        "concepts": ["python.dictionaries", "python.json", "python.exceptions"],
        "tests": [("{'user': {'name': 'Dushyant'}}", "Dushyant", False, "Nested dictionary"), ("{}", "Unknown", False, "Missing keys should not crash"), ("{'user': {}}", "Unknown", True, "Hidden test")],
        "solution": "def get_name(data):\n    return data.get('user', {}).get('name', 'Unknown')\n",
        "wrong_code": "def get_name(data):\n    return data['user']['name']\n",
    },
    {
        "title": "Average marks safely",
        "lesson_sort_order": 8,
        "prompt": "Write `average_marks(marks)` that returns the average of the list as a float. Return 0 for an empty list instead of crashing. Watch out: returning inside the loop is a logic error.",
        "starter_code": "def average_marks(marks):\n    # Guard empty list, sum with a loop, divide after the loop\n    pass\n",
        "difficulty": "medium",
        "hint": "If not marks: return 0. Then total / len(marks) after the loop finishes.",
        "concepts": ["python.debugging", "python.loops", "python.lists", "python.conditions"],
        "tests": [("[80, 90, 100]", "90.0", False, "Average of three"), ("[]", "0", False, "Empty must not divide by zero"), ("[50, 70]", "60.0", True, "Hidden test")],
        "solution": "def average_marks(marks):\n    if not marks:\n        return 0\n    total = 0\n    for mark in marks:\n        total += mark\n    return total / len(marks)\n",
        "wrong_code": "def average_marks(marks):\n    total = 0\n    for mark in marks:\n        total += mark\n        return total / len(marks)\n    return 0\n",
    },
    {
        "title": "Safe divide",
        "lesson_sort_order": 8,
        "prompt": "Write `safe_divide(pair)` where pair is a list [a, b]. Return a / b, but return 0 when b is 0 instead of crashing.",
        "starter_code": "def safe_divide(pair):\n    # Unpack, guard zero, then divide\n    pass\n",
        "difficulty": "easy",
        "hint": "a, b = pair. If b == 0: return 0 before dividing.",
        "concepts": ["python.debugging", "python.conditions", "python.functions"],
        "tests": [("[10, 2]", "5.0", False, "Normal division"), ("[10, 0]", "0", False, "Zero divisor returns 0"), ("[9, 3]", "3.0", True, "Hidden test")],
        "solution": "def safe_divide(pair):\n    a, b = pair\n    if b == 0:\n        return 0\n    return a / b\n",
        "wrong_code": "def safe_divide(pair):\n    a, b = pair\n    return a / b\n",
    },
]
