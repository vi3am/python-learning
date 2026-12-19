---
title: Functions
lesson: 4
status: covered
tags:
  - python
  - functions
  - scope
practice:
  - user_manager.py
  - score_def.py
---

[← Home (README)](../README.md) · Lesson 4

# Functions

A **function** is a named, reusable block of code that performs a specific task.

You define a function once using `def`, then **call** it by writing its name followed by parentheses `()`:

```python
def greet():
    print("Hello, welcome to Python!")


greet()
```

Output:

```text
Hello, welcome to Python!
```

Functions prevent duplicated code and make larger programs much easier to organize.

---

## Parameters and Arguments

- **Parameters** are the placeholder variable names listed in the function definition.
- **Arguments** are the real values you pass in when you call the function.

```python
def introduce(name, age, country):
    print("My name is", name)
    print("I am", age, "years old")
    print("I live in", country)


introduce("Visal", 22, "Cambodia")
```

Output:

```text
My name is Visal
I am 22 years old
I live in Cambodia
```

In this example:
- `name`, `age`, and `country` are **parameters**.
- `"Visal"`, `22`, and `"Cambodia"` are **arguments**.

---

## Returning Values

Use `return` when a function needs to send a result back to the code that called it.

**Why `return` is different from `print()`:**
- `print()` only displays text on your screen; your code cannot store or reuse that value later.
- `return` hands the result back so you can save it in a variable or use it in another calculation.

```python
def add(a, b):
    return a + b


result = add(10, 20)

print(result)       # 30
print(result * 2)   # 60 (we can reuse the returned value)
```

> **Note:** A function without a `return` statement automatically returns `None`.

---

## Returning Multiple Values

A function can return several values separated by commas. Python groups them into a [tuple](06-tuples.md), which you can unpack into separate variables:

```python
def get_user():
    name = "Visal"
    age = 22
    country = "Cambodia"

    return name, age, country


name, age, country = get_user()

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

---

## Positional and Keyword Arguments

There are two ways to pass arguments into a function:

- **Positional arguments:** Matched to parameters by their position (order matters).
- **Keyword arguments:** Matched to parameters by name (`parameter=value`), so order doesn't matter and the call is easier to read.

```python
def introduce(name, age, country):
    print(name)
    print(age)
    print(country)


# Positional arguments
introduce("Visal", 22, "Cambodia")

# Keyword arguments
introduce(country="Cambodia", name="Visal", age=22)
```

---

## Default Arguments

A **default argument** provides a fallback value when the caller skips that argument:

```python
def greet(name="Guest"):
    print(f"Hello, {name}!")


greet()         # Uses default ("Guest")
greet("Visal")  # Uses "Visal"
```

Output:

```text
Hello, Guest!
Hello, Visal!
```

---

## Local and Global Variables

Where you define a variable controls where Python can access it (**scope**):

- A **local variable** is created inside a function and only exists inside that function:

```python
def greet():
    message = "Hello, Python!"
    print(message)


greet()

# print(message)  # Raises NameError: name 'message' is not defined
```

- A **global variable** is created outside all functions and can be read inside them:

```python
name = "Visal"


def greet():
    print("Hello", name)


greet()
```

> **Best practice:** Prefer passing values into functions as parameters instead of relying heavily on global variables. That keeps functions predictable and easy to test.

---

## Practice Files

- [score_def.py](../score_def.py) — uses `return`, keyword arguments, and loops over candidates.
- [user_manager.py](../user_manager.py) — splits user creation, display, and counting into separate functions.

---

## Connections

- **Previous:** [Tuples](06-tuples.md)
- **Next:** [OOP: Classes and Objects](08-oop-classes-and-objects.md)
- **Related:**
  - [Variables and Data Types](02-variables-and-data-types.md) — variable types and scope
  - [LLM API Requests](11-llm-api-requests.md) — wrapping AI calls inside reusable functions (`ask_openai`, `ask_gemini`, `analyze_resume`)
