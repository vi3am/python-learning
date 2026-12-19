---
title: Dictionaries
lesson: 3
status: covered
tags:
  - python
  - fundamentals
  - data-structures
  - dictionaries
practice:
  - candidate_manager.py
  - user_manager.py
  - score_def.py
---

[← Home (README)](../README.md) · Lesson 3

# Dictionaries

A **dictionary** (`dict`) stores data as **`key: value`** pairs inside curly braces `{}`.

Think of a dictionary like a contact card on your phone: instead of remembering an index number like `0`, you look up information using a clear label (the **key**), such as `"name"` or `"age"`.

```python
user = {
    "name": "Visal",
    "age": 22,
    "country": "Cambodia",
}

print(user["name"])
```

Output:

```text
Visal
```

---

## Adding and Updating Values

Assigning a value to an existing key updates it; assigning to a new key adds it:

```python
user["age"] = 23                      # Updates "age"
user["email"] = "visal@example.com"   # Adds new key "email"

print(user)
```

Output:

```text
{'name': 'Visal', 'age': 23, 'country': 'Cambodia', 'email': 'visal@example.com'}
```

---

## Safely Reading Keys with `.get()`

Using square brackets like `user["phone"]` crashes with a `KeyError` if `"phone"` does not exist.

When a key might be missing, use `.get()`—it safely returns `None` (or a default value you provide) instead of crashing:

```python
print(user.get("phone"))
print(user.get("phone", "Not provided"))
```

Output:

```text
None
Not provided
```

---

## Common Dictionary Methods

| Method | What it does |
|---|---|
| `user.keys()` | Returns all keys in the dictionary |
| `user.values()` | Returns all values in the dictionary |
| `user.items()` | Returns all `(key, value)` pairs |
| `user.get(key, default)` | Returns the value for `key`, or `default` if `key` is missing |
| `user.pop(key)` | Removes `key` and returns its value |
| `user.update(other)` | Adds or overwrites key-value pairs from another dictionary |

---

## Looping Through Dictionaries

```python
user = {
    "name": "Visal",
    "age": 22,
    "country": "Cambodia",
}

# Loop through keys
for key in user:
    print(key)

# Loop through values
for value in user.values():
    print(value)

# Loop through both keys and values
for key, value in user.items():
    print(f"{key}: {value}")
```

Output of the third loop:

```text
name: Visal
age: 22
country: Cambodia
```

---

## Nested Data

Dictionaries can hold values of any type, including [lists](03-lists.md), [tuples](06-tuples.md), and other dictionaries:

```python
candidate = {
    "name": "Dara",
    "experience": 3,
    "skills": ["Python", "FastAPI", "SQL"],
}

print("Candidate:", candidate["name"])
print("Experience:", candidate["experience"], "years")

for skill in candidate["skills"]:
    print("-", skill)
```

Output:

```text
Candidate: Dara
Experience: 3 years
- Python
- FastAPI
- SQL
```

---

## Practice Files

- [candidate_manager.py](../candidate_manager.py) — dictionary storing a nested `skills` list and `location` tuple.
- [user_manager.py](../user_manager.py) — builds and displays a list of user dictionaries.
- [score_def.py](../score_def.py) — passes candidate dictionaries into a scoring function.

---

## Connections

- **Previous:** [For Loops](04-for-loops.md)
- **Next:** [Tuples](06-tuples.md)
- **Related:**
  - [Lists](03-lists.md) — often combined with dictionaries as a list of records
  - [LLM API Requests](11-llm-api-requests.md) — `main.py` uses a `PROVIDERS` dictionary to route between OpenAI and Gemini
