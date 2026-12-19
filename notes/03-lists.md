---
title: Lists
lesson: 2
status: covered
tags:
  - python
  - fundamentals
  - data-structures
  - lists
practice:
  - student_manager.py
  - candidate_manager.py
---

[← Home (README)](../README.md) · Lesson 2

# Lists

A **list** stores multiple values in order inside square brackets `[]`. Lists are **mutable**, meaning you can add, remove, update, and reorder items after creating the list.

```python
skills = ["Python", "Java", "SQL"]

print(skills[0])   # Python (first item)
print(skills[1])   # Java   (second item)
print(skills[-1])  # SQL    (last item)
```

> **Important:** Python starts counting at **`0`**, not `1`. Index `0` is the first item. Negative indexes count backward from the end (`-1` is the last item).

---

## Adding and Removing Items

```python
skills = ["Python", "Java", "SQL"]

skills.append("Git")       # Add an item to the end
skills.remove("Java")      # Remove the matching item
last_skill = skills.pop()  # Remove AND return the last item

print(skills)
print(last_skill)
```

Output:

```text
['Python', 'SQL']
Git
```

---

## Common List Operations

| Operation | What it does |
|---|---|
| `items.append(value)` | Adds one value to the end of the list |
| `items.extend(other_list)` | Adds every item from another list to the end |
| `items.remove(value)` | Removes the first matching value |
| `items.pop(index)` | Removes and returns the item at `index` (or the last item if omitted) |
| `items.sort()` | Sorts the list in place (alphabetically or numerically) |
| `items.reverse()` | Reverses the order of the list in place |
| `len(items)` | Returns how many items are in the list |
| `value in items` | Returns `True` if `value` exists in the list, otherwise `False` |

Example:

```python
skills = ["Python", "Java", "SQL"]

print(len(skills))         # 3
print("Python" in skills)  # True

skills.sort()
print(skills)              # ['Java', 'Python', 'SQL']
```

---

## Practice Files

- [student_manager.py](../student_manager.py) — creates a `skills` list, prints each skill, and counts them with `len()`.
- [candidate_manager.py](../candidate_manager.py) — stores a `skills` list inside a dictionary and adds `"Docker"` with `.append()`.

---

## Connections

- **Previous:** [Variables and Data Types](02-variables-and-data-types.md)
- **Next:** [For Loops](04-for-loops.md)
- **Related:**
  - [Dictionaries](05-dictionaries.md) — lists often live inside dictionaries (e.g., `candidate["skills"]`)
  - [Tuples](06-tuples.md) — similar to lists, but unchangeable (immutable)
  - [OOP: Classes and Objects](08-oop-classes-and-objects.md) — storing multiple objects in a list
