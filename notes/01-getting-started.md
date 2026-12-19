---
title: Getting Started
lesson: 1
status: covered
tags:
  - python
  - setup
  - environment
---

[← Home (README)](../README.md) · Lesson 1

# Getting Started

Before writing Python code, you need a clean setup where your editor, Python interpreter, and project packages stay organized.

---

## 1. Requirements

Make sure these tools are installed:

- **Python 3** — runs your Python scripts
- **Visual Studio Code (VS Code)** — a free code editor for writing code
- **Python extension for VS Code** — adds syntax highlighting, autocomplete, and error hints
- **Terminal** — the command-line window where you run scripts and install tools

Check your Python version in the terminal:

```bash
python3 --version
```

*(On Windows, use `python --version` if `python3` is not recognized.)*

Check that **pip** (Python's package installer) is available:

```bash
python3 -m pip --version
```

---

## 2. Create a Project Folder

Create a dedicated folder for your Python exercises and move into it:

```bash
mkdir -p ~/development/python-learning
cd ~/development/python-learning
```

- `mkdir -p` creates the folder (and any missing parent folders).
- `cd` ("change directory") moves your terminal inside that folder.

---

## 3. Create a Virtual Environment

A **virtual environment** is an isolated workspace for one project. Think of it like giving each project its own toolbox—installing a package for one project won't conflict with another project.

Create a virtual environment named `.venv`:

```bash
python3 -m venv .venv
```

Activate it before running commands in your project:

- **macOS / Linux:**

  ```bash
  source .venv/bin/activate
  ```

- **Windows (PowerShell):**

  ```powershell
  .venv\Scripts\Activate.ps1
  ```

- **Windows (Command Prompt):**

  ```cmd
  .venv\Scripts\activate
  ```

When active, you will see `(.venv)` at the beginning of your terminal prompt.

To turn it off when you finish working:

```bash
deactivate
```

---

## 4. Install Packages

A **package** is reusable code written by other developers. Install packages using `pip` while `.venv` is active:

```bash
python -m pip install package-name
```

For example:

```bash
python -m pip install requests
```

> **Tip:** Running `python -m pip` guarantees packages install into your active `.venv` instead of your global system Python.

---

## 5. Run a Python File

Run any Python file from the terminal:

```bash
python3 main.py
```

When your virtual environment is activated, you can also run:

```bash
python main.py
```

> **Tip:** If a filename contains spaces (like `OOP practice.py`), wrap it in quotes:
> ```bash
> python "OOP practice.py"
> ```

---

## 6. Project Structure

```text
python-learning/
│
├── .venv/                 # Virtual environment (installed packages live here)
├── .env                   # Your private API keys (never commit or share this)
├── .example.env           # Template showing which environment variables are needed
├── .gitignore             # Tells Git to ignore .env, .venv/, and __pycache__/
├── student_manager.py     # Lesson 2 practice
├── candidate_manager.py   # Lesson 3 practice
├── user_manager.py        # Lesson 4 practice
├── score_def.py           # Lesson 4 practice
├── OOP practice.py        # Lesson 5 practice
├── main.py                # Lesson 6 practice
├── notes/                 # Connected Obsidian-style study notes
└── README.md              # Main hub (Map of Content)
```

> **Note:** `__pycache__/` is a temporary folder Python creates automatically to speed up running code—it is safe to ignore in [.gitignore](../.gitignore).

---

## Connections

- **Previous:** [Home (README)](../README.md)
- **Next:** [Variables and Data Types](02-variables-and-data-types.md)
- **Related:**
  - [LLM and API Basics](10-llm-and-api-basics.md) — uses `.venv`, `pip`, `.env`, and [.gitignore](../.gitignore)
