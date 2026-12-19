import os
import sys

from dotenv import load_dotenv

load_dotenv()

OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-5.5")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")


def require_key(name: str) -> str:
    key = os.getenv(name)
    if not key:
        sys.exit(f"Missing {name}. Add it to your .env file.")
    return key


def ask_openai(question: str) -> str:
    from openai import OpenAI

    client = OpenAI(api_key=require_key("OPENAI_API_KEY"))
    response = client.responses.create(model=OPENAI_MODEL, input=question)
    return response.output_text


def ask_gemini(question: str) -> str:
    from google import genai

    client = genai.Client(api_key=require_key("GEMINI_API_KEY"))
    response = client.models.generate_content(model=GEMINI_MODEL, contents=question)
    return response.text or "(No text returned. The response may have been blocked.)"


PROVIDERS = {
    "openai": ask_openai,
    "gemini": ask_gemini,
}


def main() -> None:
    provider = input(f"Choose AI ({'/'.join(PROVIDERS)}): ").strip().lower()
    if provider not in PROVIDERS:
        sys.exit(f"Invalid provider. Choose from: {', '.join(PROVIDERS)}.")

    question = input("Ask AI something: ").strip()
    if not question:
        sys.exit("Question can't be empty.")

    try:
        answer = PROVIDERS[provider](question)
    except Exception as e:
        sys.exit(f"{provider} request failed: {e}")

    print(f"\n{provider.title()} Response:")
    print(answer)


if __name__ == "__main__":
    main()