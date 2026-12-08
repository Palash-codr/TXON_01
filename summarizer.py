"""
TXON_01 - Basic Prompting & Text Summarizer (Google Gemini version)

Reads text from the console or a .txt file, asks a Gemini model for a
3-bullet summary, prints it, and optionally saves it to a file.
"""

import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = (
    "You are a concise assistant. You summarize text accurately and "
    "never add information that is not in the text."
)

USER_PROMPT_TEMPLATE = (
    "Summarize the following text into exactly 3 bullet points. "
    "Each bullet must be one short sentence. Start each line with '- '.\n\n"
    "TEXT:\n{text}"
)


def load_text_from_console() -> str:
    print("Paste or type your text. Press Enter, then Ctrl+Z and Enter (Windows) "
          "or Ctrl+D (Mac/Linux) to finish:\n")
    return sys.stdin.read().strip()


def load_text_from_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read().strip()


def summarize(client: genai.Client, text: str) -> str:
    response = client.models.generate_content(
        model=MODEL,
        contents=USER_PROMPT_TEMPLATE.format(text=text),
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.3,
            max_output_tokens=200,
        ),
    )
    return response.text.strip()


def main() -> None:
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        sys.exit("Error: GEMINI_API_KEY not found. Check your .env file.")

    client = genai.Client(api_key=api_key)

    print("Choose input source:")
    print("  1. Type or paste text")
    print("  2. Load from a .txt file")
    choice = input("Enter 1 or 2: ").strip()

    if choice == "2":
        path = input("Path to .txt file: ").strip().strip('"')
        text = load_text_from_file(path)
    else:
        text = load_text_from_console()

    if not text:
        sys.exit("No text provided.")

    print("\nGenerating summary...\n")
    summary = summarize(client, text)

    print("=" * 40)
    print("SUMMARY")
    print("=" * 40)
    print(summary)
    print("=" * 40)

    if input("\nSave to file? (y/n): ").strip().lower() == "y":
        out_path = input("Output file name (e.g. summary.txt): ").strip() or "summary.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(summary + "\n")
        print(f"Saved to {out_path}")


if __name__ == "__main__":
    main()
