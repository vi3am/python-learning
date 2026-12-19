---
title: LLM and API Basics
lesson: 6
status: covered
tags:
  - python
  - ai
  - llm
  - api
  - env
practice:
  - .example.env
  - .gitignore
  - main.py
---

[← Home (README)](../README.md) · Lesson 6 (Part 1)

# LLM and API Basics

Now that you know variables, collections, functions, and objects, you have everything needed to connect Python to real AI models!

---

## What Is an LLM?

An **LLM (Large Language Model)** is an AI system trained on large amounts of text so it can answer questions, summarize information, write code, and analyze text. Examples include OpenAI's GPT models and Google's Gemini models.

Instead of running a giant AI model directly on your computer, your Python script sends a prompt over the internet and receives the model's response.

---

## What Is an API?

An **API (Application Programming Interface)** is a structured way for two programs to communicate.

Think of a restaurant:
- **Your Python program** is the customer placing an order.
- **The AI provider's server** is the kitchen preparing the answer.
- **The API** is the waiter carrying your request to the server and bringing the reply back to your code.

---

## API Keys and Environment Variables

To use an AI API, you need an **API key**—a secret password tied to your account.

**Never paste your API key directly inside a `.py` file.** If you upload your code to GitHub, anyone can copy your key and use your account.

Instead, store keys as **environment variables** in a `.env` file:

1. Copy the template file [.example.env](../.example.env) to create `.env`:

   ```bash
   cp .example.env .env
   ```

2. Open `.env` and paste your key(s):

   ```text
   OPENAI_API_KEY=your-openai-key-here
   GEMINI_API_KEY=your-gemini-key-here
   ```

3. Verify [.gitignore](../.gitignore) includes `.env` so Git never uploads your secret keys:

   ```text
   .env
   .venv/
   __pycache__/
   ```

Your Python code then reads the key safely with `os.getenv("OPENAI_API_KEY")` after calling `load_dotenv()`.

---

## Installing the AI SDKs

An **SDK (Software Development Kit)** is a helper package that makes calling an API much easier than writing raw web requests.

Make sure your [virtual environment](01-getting-started.md#3-create-a-virtual-environment) (`.venv`) is active, then install the packages used by [main.py](../main.py):

```bash
python -m pip install openai google-genai python-dotenv
```

- `openai` — official OpenAI Python SDK
- `google-genai` — official Google GenAI (Gemini) Python SDK
- `python-dotenv` — loads variables from your `.env` file into Python

---

## Connections

- **Previous:** [OOP: Encapsulation, Inheritance, and Mini Project](09-oop-pillars-and-project.md)
- **Next:** [Making LLM API Requests](11-llm-api-requests.md)
- **Related:**
  - [Getting Started](01-getting-started.md) — virtual environments, `pip`, and project structure
  - [Functions](07-functions.md) — organizing API helper functions
