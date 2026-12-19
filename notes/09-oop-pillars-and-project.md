---
title: OOP - Encapsulation, Inheritance, and Mini Project
lesson: 5
status: covered
tags:
  - python
  - oop
  - encapsulation
  - inheritance
  - mini-project
practice:
  - OOP practice.py
---

[← Home (README)](../README.md) · Lesson 5 (Part 2)

# OOP: Encapsulation, Inheritance, and Mini Project

Once you understand [classes and objects](08-oop-classes-and-objects.md), you can protect data with **encapsulation** and reuse classes with **inheritance**.

---

## Encapsulation

**Encapsulation** means grouping data and methods together while controlling how internal data can be read or changed.

For example, a `BankAccount` shouldn't let outside code freely set a negative deposit. Instead, `deposit()` checks the amount before updating `_balance`:

```python
class BankAccount:

    def __init__(self, balance):
        self._balance = balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance


account = BankAccount(100)
account.deposit(50)

print(account.get_balance())
```

Output:

```text
150
```

> **Note:** Starting an attribute with a single underscore (`_balance`) is a Python **convention** meaning *"intended for internal use inside this class—use the class methods rather than modifying this directly."*

---

## Inheritance

**Inheritance** lets a new class reuse and extend an existing class so you don't repeat code.

```python
class User:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}")


class PremiumUser(User):

    def access_premium_features(self):
        print("Premium features unlocked!")


user = PremiumUser("Visal")

user.introduce()
user.access_premium_features()
```

Output:

```text
My name is Visal
Premium features unlocked!
```

- `User` is the **parent class** (base class).
- `PremiumUser` is the **child class** (subclass).
- `PremiumUser(User)` means `PremiumUser` inherits attributes and methods from `User`.

### Using `super()`

When a child class adds its own `__init__()`, use `super().__init__(...)` to run the parent class's setup code first instead of copying it:

```python
class User:

    def __init__(self, name):
        self.name = name


class PremiumUser(User):

    def __init__(self, name, membership):
        super().__init__(name)
        self.membership = membership


user = PremiumUser("Visal", "Gold")

print(user.name)
print(user.membership)
```

Output:

```text
Visal
Gold
```

---

## Method Overriding

A child class can replace a method inherited from its parent with its own custom version. This is called **method overriding**:

```python
class User:

    def introduce(self):
        print("I am a user.")


class PremiumUser(User):

    def introduce(self):
        print("I am a premium user.")


user = PremiumUser()
user.introduce()
```

Output:

```text
I am a premium user.
```

---

## Mini Project: SkillBridge User Manager

This example combines classes, objects, attributes, methods, [lists](03-lists.md), and [`for` loops](04-for-loops.md):

```python
class User:

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.skills = []

    def add_skill(self, skill):
        self.skills.append(skill)

    def display_profile(self):
        print("----- User Profile -----")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Skills: {', '.join(self.skills)}")


# Create users
user1 = User("Visal", "visal@example.com")
user2 = User("Dara", "dara@example.com")

# Add skills
user1.add_skill("Python")
user1.add_skill("Backend Development")

user2.add_skill("UI Design")
user2.add_skill("Figma")

# Store objects in a list and display all profiles
users = [user1, user2]

for user in users:
    user.display_profile()
```

> **What does `', '.join(self.skills)` do?** `.join()` turns a list of strings into one comma-separated string—for example, `["UI Design", "Figma"]` becomes `"UI Design, Figma"`.

Output:

```text
----- User Profile -----
Name: Visal
Email: visal@example.com
Skills: Python, Backend Development
----- User Profile -----
Name: Dara
Email: dara@example.com
Skills: UI Design, Figma
```

---

## Practice File

- [OOP practice.py](../OOP%20practice.py) — builds a `Candidate` class using the same pattern as SkillBridge User Manager.

---

## Connections

- **Previous:** [OOP: Classes and Objects](08-oop-classes-and-objects.md)
- **Next:** [LLM and API Basics](10-llm-and-api-basics.md)
- **Related:**
  - [For Loops](04-for-loops.md) — iterating over `users` or `candidates`
  - [Lists](03-lists.md) — `.append()` and `.extend()` inside class methods
