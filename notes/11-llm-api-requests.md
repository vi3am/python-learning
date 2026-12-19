---
title: Making LLM API Requests
lesson: 6
status: covered
tags:
  - python
  - ai
  - llm
  - openai
  - gemini
practice:
  - main.py
---

[← Home (README)](../README.md) · Lesson 6 (Part 2)

# Making LLM API Requests

Once your `.env` file and SDKs are ready (see [LLM and API Basics](10-llm-and-api-basics.md)), you can send prompts from Python in just a few lines.

---

## Making the First LLM Request

Here is a minimal example calling OpenAI (the same pattern used in `ask_openai()` inside [main.py](../main.py)):

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API keys from .env
load_dotenv()

# Create the client using your API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Send a prompt and print the response
response = client.responses.create(
    model="gpt-5.5",
    input="Explain what a Python dictionary is in 2 simple sentences.",
)

print(response.output_text)
```

And here is the same request using Gemini (matching `ask_gemini()` in [main.py](../main.py)):

```python
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents="Explain what a Python dictionary is in 2 simple sentences.",
)

print(response.text)
```

---

## Building an Interactive AI Program

Look at [main.py](../main.py) in this repository—it brings together several lessons you already learned:

1. **Environment variables** (`load_dotenv()` and `os.getenv()`) keep your keys safe and let you override `OPENAI_MODEL` or `GEMINI_MODEL`.
2. **[Functions](07-functions.md)** (`require_key`, `ask_openai`, `ask_gemini`) keep each task small and organized.
3. **A [Dictionary](05-dictionaries.md)** (`PROVIDERS = {"openai": ask_openai, "gemini": ask_gemini}`) maps the user's choice (`"openai"` or `"gemini"`) directly to the right function.
4. **Terminal input** (`input(...)`) asks which AI provider you want to use and what question to ask.
5. **Basic error handling** (`try ... except`, covered in Lesson 7) catches API or network errors cleanly instead of crashing with a confusing traceback.

Run it with:

```bash
python main.py
```

Example terminal session:

```text
Choose AI (openai/gemini): gemini
Ask AI something: What is a tuple in Python?

Gemini Response:
A tuple is an ordered, unchangeable (immutable) collection of items in Python...
```

---

## Resume Analysis Example

By wrapping an LLM call inside a **[function](07-functions.md)**, you can build practical tools—like analyzing a candidate's resume against a target job role:

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def analyze_resume(resume_text, target_role):
    prompt = f"""
    Compare this resume for the role of {target_role}.
    List:
    1. Top 3 matching strengths
    2. Top 2 missing skills or gaps
    3. One short improvement tip

    Resume:
    {resume_text}
    """

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-5.5"),
        input=prompt,
    )
    return response.output_text


sample_resume = """
Visal — Junior Developer
Skills: Python, Git, SQL, basic OOP, OpenAI and Gemini API integration.
Projects: Built Candidate Manager and CLI AI assistant in Python.
"""

feedback = analyze_resume(sample_resume, "Junior Python Backend Developer")
print(feedback)
```

---

## Connections

- **Previous:** [LLM and API Basics](10-llm-and-api-basics.md)
- **Next:** [Home (README)](../README.md) (Upcoming: Lesson 7 — Error Handling)
- **Related:**
  - [Dictionaries](05-dictionaries.md) — `PROVIDERS` lookup table in [main.py](../main.py)
  - [Functions](07-functions.md) — `require_key()`, `ask_openai()`, `ask_gemini()`, and `analyze_resume()`
  - [Variables and Data Types](02-variables-and-data-types.md) — f-strings used to build dynamic prompts
