---
title: Variables and Data Types
lesson: 2
status: covered
tags:
  - python
  - fundamentals
  - variables
  - data-types
practice:
  - student_manager.py
---

[← Home (README)](../README.md) · Lesson 2

# Variables and Data Types

A **variable** is like a labeled box where you store a value so you can use or update it later.

```python
name = "Visal"
age = 22
height = 1.70
is_student = True
phone = None

print(name)
print(age)
print(height)
print(is_student)
print(phone)
```

Output:

```text
Visal
22
1.7
True
None
```

Python automatically detects the **data type** from the value you assign (you don't have to declare types manually). Also notice that decimal numbers like `1.70` drop trailing zeros when printed (`1.7`).

---

## Common Python Data Types

| Data Type | Meaning | Example | Deep Dive |
|---|---|---|---|
| `str` | Text (string), wrapped in quotes | `"Visal"` | — |
| `int` | Whole number (integer) | `22` | — |
| `float` | Number with a decimal point | `1.70` | — |
| `bool` | Logical `True` or `False` | `True` | — |
| `None` | Intentionally empty / no value yet | `None` | — |
| `list` | Ordered collection you can change (**mutable**) | `[1, 2, 3]` | [Lists](03-lists.md) |
| `dict` | Collection of `key: value` pairs | `{"name": "Visal"}` | [Dictionaries](05-dictionaries.md) |
| `tuple` | Ordered collection you cannot change (**immutable**) | `(10, 20)` | [Tuples](06-tuples.md) |

---

## Checking Types with `type()`

Use `type()` anytime you want to check what kind of value a variable holds:

```python
name = "Visal"
age = 22

print(type(name))  # <class 'str'>
print(type(age))   # <class 'int'>
```

---

## Formatting Text with f-strings

Putting an `f` right before opening quotes lets you insert variables directly inside `{}` curly braces. This is called an **f-string** (formatted string):

```python
name = "Visal"
age = 22

print(f"My name is {name} and I am {age} years old.")
```

Output:

```text
My name is Visal and I am 22 years old.
```

---

## Practice File

- Run [student_manager.py](../student_manager.py) (`python student_manager.py`) to see variables (`name`, `age`, `is_student`) used with lists and loops.

---

## Connections

- **Previous:** [Getting Started](01-getting-started.md)
- **Next:** [Lists](03-lists.md)
- **Related:**
  - [Dictionaries](05-dictionaries.md) — store labeled variables together as key-value pairs
  - [Tuples](06-tuples.md) — immutable sequences
  - [Functions](07-functions.md) — local vs. global variable scope
