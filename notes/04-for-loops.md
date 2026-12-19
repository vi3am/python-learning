---
title: For Loops
lesson: 2
status: covered
tags:
  - python
  - fundamentals
  - loops
practice:
  - student_manager.py
  - score_def.py
---

[← Home (README)](../README.md) · Lesson 2

# For Loops

A **`for` loop** repeats an action for every item in a collection so you don't have to write the same line over and over.

```python
skills = ["Python", "Java", "SQL"]

for skill in skills:
    print("I am learning:", skill)
```

Output:

```text
I am learning: Python
I am learning: Java
I am learning: SQL
```

How Python runs this loop:
1. Pass 1: `skill` becomes `"Python"` and prints it.
2. Pass 2: `skill` becomes `"Java"` and prints it.
3. Pass 3: `skill` becomes `"SQL"` and prints it.

> **Note:** Indentation (4 spaces) tells Python which lines belong inside the loop.

---

## Using `range()`

Use `range(stop)` when you want a sequence of numbers. Python starts at `0` and stops **before** the `stop` value:

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

You can also combine `range()` and `len()` to loop using position numbers:

```python
skills = ["Python", "Java", "SQL"]

for index in range(len(skills)):
    print(index, skills[index])
```

Output:

```text
0 Python
1 Java
2 SQL
```

---

## Looping Through a List of Dictionaries

In real apps, data often comes as a list of records (like users or candidates), where each record is a dictionary:

```python
candidates = [
    {"name": "Dara", "score": 85},
    {"name": "Sokha", "score": 92},
    {"name": "Visal", "score": 78},
]

for candidate in candidates:
    print(candidate["name"], candidate["score"])
```

Output:

```text
Dara 85
Sokha 92
Visal 78
```

---

## Practice Files

- [student_manager.py](../student_manager.py) — loops over a `skills` list.
- [score_def.py](../score_def.py) — loops over a list of candidate dictionaries and calculates each candidate's score.

---

## Connections

- **Previous:** [Lists](03-lists.md)
- **Next:** [Dictionaries](05-dictionaries.md)
- **Related:**
  - [Dictionaries](05-dictionaries.md) — looping over keys, values, and `.items()`
  - [OOP Pillars and Mini Project](09-oop-pillars-and-project.md) — looping over a list of `User` or `Candidate` objects
