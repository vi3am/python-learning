---
title: Tuples
lesson: 3
status: covered
tags:
  - python
  - fundamentals
  - data-structures
  - tuples
practice:
  - candidate_manager.py
---

[← Home (README)](../README.md) · Lesson 3

# Tuples

A **tuple** looks like a [list](03-lists.md), except it uses parentheses `()` instead of square brackets `[]` and is **immutable** (locked). Once created, its items cannot be added, removed, or replaced.

**Why use a tuple instead of a list?** Use a tuple for small, fixed groups of values that shouldn't change accidentally—like GPS coordinates, RGB colors, or `(city, country)` pairs.

```python
location = (11.5564, 104.9282)

print(location)
print(location[0])
print(location[1])
```

Output:

```text
(11.5564, 104.9282)
11.5564
104.9282
```

---

## Membership Checks

Just like lists, you can check whether a value is inside a tuple using `in`:

```python
numbers = (10, 20, 30)

print(20 in numbers)  # True
```

---

## Tuple Unpacking

You can unpack a tuple by assigning its items to separate variables on one line:

```python
user = ("Visal", 22, "Cambodia")

name, age, country = user

print(name)
print(age)
print(country)
```

Output:

```text
Visal
22
Cambodia
```

> **Note:** The number of variables on the left must match the number of items in the tuple, or Python will raise a `ValueError`.

---

## Practice File

- [candidate_manager.py](../candidate_manager.py) — stores `"location": ("Phnom Penh", "Cambodia")` inside a dictionary and unpacks it with `city, country = candidate["location"]`.

---

## Connections

- **Previous:** [Dictionaries](05-dictionaries.md)
- **Next:** [Functions](07-functions.md)
- **Related:**
  - [Lists](03-lists.md) — mutable alternative when items need to change
  - [Functions](07-functions.md) — returning multiple comma-separated values creates a tuple automatically
