---
title: OOP - Classes and Objects
lesson: 5
status: covered
tags:
  - python
  - oop
  - classes
  - objects
practice:
  - OOP practice.py
---

[← Home (README)](../README.md) · Lesson 5 (Part 1)

# Object-Oriented Programming: Classes and Objects

**Object-Oriented Programming (OOP)** organizes code around **objects** that keep related data and actions together in one place.

Instead of keeping loose [dictionaries](05-dictionaries.md) and separate [functions](07-functions.md) scattered around, a class packages them together:
- **Attributes:** The data an object stores (e.g., `name`, `email`).
- **Methods:** Functions defined inside a class that describe what the object can do (e.g., `introduce()`, `update_email()`).

---

## Classes and Objects

- A **class** is a blueprint (like a house blueprint or cookie cutter).
- An **object** is an individual instance created from that blueprint (an actual house or each cookie).

```python
class Dog:
    pass


first_dog = Dog()
second_dog = Dog()
```

Here, `pass` is a placeholder telling Python: *"This class is intentionally empty for now."* Even though `first_dog` and `second_dog` share the same `Dog` class, they are two separate objects.

---

## The `__init__()` Method and `self`

`__init__()` (short for *initialize*) is a special method Python calls automatically whenever you create a new object. It sets up the object's starting data.

**What is `self`?** `self` simply means **"this specific object right here."** When you create `user1` and `user2`, `self` lets Python keep `user1.name` separate from `user2.name`.

```python
class User:

    def __init__(self, name, email):
        self.name = name
        self.email = email


user1 = User("Visal", "visal@example.com")
user2 = User("Dara", "dara@example.com")

print(user1.name)
print(user2.name)
```

Output:

```text
Visal
Dara
```

---

## Attributes and Methods

Attributes store information, while methods define behavior:

```python
class User:

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def introduce(self):
        print(f"My name is {self.name}")


user1 = User("Visal", "visal@example.com")
user1.introduce()
```

Output:

```text
My name is Visal
```

Notice that when you call `user1.introduce()`, you don't pass `self` manually—Python automatically passes `user1` as `self`.

---

## Updating an Object's Data

Methods can update an object's attributes safely:

```python
class User:

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def update_email(self, new_email):
        self.email = new_email


user1 = User("Visal", "old@example.com")
user1.update_email("new@example.com")

print(user1.email)
```

Output:

```text
new@example.com
```

---

## Practice File

- [OOP practice.py](../OOP%20practice.py) — defines a `Candidate` class with `__init__()`, `add_skill()`, `add_skills()`, and `display_candidate()`. Run it with:
  ```bash
  python "OOP practice.py"
  ```

---

## Connections

- **Previous:** [Functions](07-functions.md)
- **Next:** [OOP: Encapsulation, Inheritance, and Mini Project](09-oop-pillars-and-project.md)
- **Related:**
  - [Lists](03-lists.md) — storing `self.skills` and looping through objects
  - [Functions](07-functions.md) — methods are functions attached to a class
