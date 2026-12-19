# Python Learning Notes

Welcome! This repository is a beginner-friendly knowledge base for learning Python fundamentals and taking your first steps into AI development.

Instead of one huge file, these notes are split into **connected atomic notes** inside [`notes/`](notes/01-getting-started.md)—just like an **Obsidian vault**. You can open this folder as a vault in **Obsidian** to explore the Graph View and backlinks, or browse everything directly on **GitHub** and **VS Code**.

> **How to study:** Start at Lesson 1, follow the **Previous / Next / Related** links at the bottom of each note, and run the linked `.py` practice files in your terminal.

---

## Knowledge Graph

```mermaid
flowchart LR
    Hub["README (Map of Content)"] --> L1["01 Getting Started"]
    L1 --> L2["02 Variables & Data Types"]
    L2 --> L3["03 Lists"]
    L3 --> L4["04 For Loops"]
    L4 --> L5["05 Dictionaries"]
    L5 --> L6["06 Tuples"]
    L6 --> L7["07 Functions"]
    L7 --> L8["08 OOP: Classes & Objects"]
    L8 --> L9["09 OOP: Pillars & Project"]
    L9 --> L10["10 LLM & API Basics"]
    L10 --> L11["11 LLM API Requests"]

    L1 -. ".venv & .env" .-> L10
    L5 -. "PROVIDERS dict" .-> L11
    L7 -. "API functions" .-> L11
```

---

## Learning Roadmap

| Lesson | Topic | Status | Notes | Practice Files |
|---|---|---|---|---|
| 1 | Python Installation & Environment | Covered | [Getting Started](notes/01-getting-started.md) | `.venv/`, [.gitignore](.gitignore) |
| 2 | Data Types, Lists, and For Loops | Covered | [Variables](notes/02-variables-and-data-types.md) · [Lists](notes/03-lists.md) · [For Loops](notes/04-for-loops.md) | [student_manager.py](student_manager.py) |
| 3 | Dictionaries and Tuples | Covered | [Dictionaries](notes/05-dictionaries.md) · [Tuples](notes/06-tuples.md) | [candidate_manager.py](candidate_manager.py) |
| 4 | Functions | Covered | [Functions](notes/07-functions.md) | [user_manager.py](user_manager.py), [score_def.py](score_def.py) |
| 5 | Classes and OOP | Covered | [Classes & Objects](notes/08-oop-classes-and-objects.md) · [OOP Pillars & Project](notes/09-oop-pillars-and-project.md) | [OOP practice.py](OOP%20practice.py) |
| 6 | Connecting Python to an LLM API | Covered | [LLM & API Basics](notes/10-llm-and-api-basics.md) · [LLM API Requests](notes/11-llm-api-requests.md) | [main.py](main.py), [.example.env](.example.env) |
| 7 | Error Handling | Upcoming | — | — |
| 8 | Chatbot with Memory | Upcoming | — | — |
| 9 | Structured Output | Upcoming | — | — |
| 10 | File Handling | Upcoming | — | — |
| 11 | API Requests | Upcoming | — | — |
| 12 | FastAPI | Upcoming | — | — |
| 13 | Database Interactions | Upcoming | — | — |
| 14 | Final Project | Upcoming | — | — |

---

## Map of Content (All Notes)

### Setup & Environment
- [01 — Getting Started](notes/01-getting-started.md) — Python 3, VS Code, `.venv`, `pip`, running `.py` files, and project layout

### Python Fundamentals
- [02 — Variables and Data Types](notes/02-variables-and-data-types.md) — `str`, `int`, `float`, `bool`, `None`, `type()`, and f-strings
- [03 — Lists](notes/03-lists.md) — zero-based indexing, `append`, `extend`, `remove`, `pop`, `sort`, `len`, and `in`
- [04 — For Loops](notes/04-for-loops.md) — iterating over lists, `range()`, indexes, and lists of dictionaries
- [05 — Dictionaries](notes/05-dictionaries.md) — key-value pairs, `.get()`, `.items()`, and nested data
- [06 — Tuples](notes/06-tuples.md) — immutable sequences, `in`, and tuple unpacking

### Functions & OOP
- [07 — Functions](notes/07-functions.md) — `def`, parameters vs. arguments, `return` vs. `print()`, multiple return values, defaults, and scope
- [08 — OOP: Classes and Objects](notes/08-oop-classes-and-objects.md) — blueprints, `__init__()`, `self`, attributes, methods, and updating object state
- [09 — OOP: Encapsulation, Inheritance, and Mini Project](notes/09-oop-pillars-and-project.md) — `_balance`, inheritance, `super()`, method overriding, and SkillBridge User Manager

### AI & LLM Integration
- [10 — LLM and API Basics](notes/10-llm-and-api-basics.md) — what LLMs and APIs are, `.env` security, and installing `openai`, `google-genai`, and `python-dotenv`
- [11 — Making LLM API Requests](notes/11-llm-api-requests.md) — first OpenAI & Gemini requests, walkthrough of [main.py](main.py), and resume analysis example

---

## Quick Start

1. Activate the virtual environment:
   ```bash
   source .venv/bin/activate
   ```
2. Run any practice script:
   ```bash
   python student_manager.py
   python candidate_manager.py
   python user_manager.py
   python score_def.py
   python "OOP practice.py"
   python main.py
   ```
3. To open these notes in **Obsidian**, choose **Open folder as vault** and select this `python-learning` folder.

---

## Useful Resources

- [Python Official Documentation](https://docs.python.org/3/) — Complete reference for Python syntax and built-in tools
- [Python Tutorial](https://docs.python.org/3/tutorial/) — Official step-by-step introduction to Python
- [VS Code Python Documentation](https://code.visualstudio.com/docs/languages/python) — Setup tips, debugging, and virtual environments in VS Code
- [OpenAI API Documentation](https://platform.openai.com/docs/) — Full guides and reference for using OpenAI models
- [OpenAI API Quickstart](https://platform.openai.com/docs/quickstart) — Official setup walkthrough for your first API call
- [OpenAI API Pricing](https://platform.openai.com/pricing) — Model pricing details to help choose cost-effective models
# python-learning
