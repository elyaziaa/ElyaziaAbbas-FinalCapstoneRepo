#!/usr/bin/env python3
"""
append_main_to_solutions_energy.py
----------------------------------------------------------
Scans all .py files under:
  /Users/admin/Desktop/Elyazia/testing/METRICS/Energy/Solutions+SampleRun/
    └── easy copy
    └── medium copy

For each file:
 - Reads the code
 - Sends it to OpenAI using your key from .env
 - Appends a runnable main() function directly to the same file
   (no markdown, no text, no explanation)
----------------------------------------------------------
⚠️ WARNING: This overwrites your files by appending the main() directly.
----------------------------------------------------------
"""

import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# ======= CONFIG =======
BASE_DIR = Path("/Users/admin/Desktop/Elyazia/testing/METRICS/Energy/Solutions+SampleRun")
SUBFOLDERS = ["easy copy", "medium copy"]
MODEL = "gpt-4o-mini"

# ======= PROMPTS =======
SYSTEM_PROMPT = (
    "You are a precise coding assistant. "
    "Append a runnable Python main() function at the end of the program that demonstrates "
    "one easy and one medium test case using the Solution class. "
    "Output ONLY valid Python code — no markdown, no explanation, no comments."
)

USER_PROMPT = (
    "Append only executable Python code with a single main() function running one easy and one medium example. "
    "No text, no markdown, no explanation — only code."
)

# ======= LOAD API KEY =======
load_dotenv("/Users/admin/Desktop/Elyazia/testing/.env")
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("❌ OPENAI_API_KEY not found in .env file!")

client = OpenAI(api_key=api_key)

# ======= FUNCTION =======
def process_file(file_path: Path):
    with open(file_path, "r") as f:
        code = f.read()

    try:
        print(f"🧠 Appending main() to: {file_path.name}")
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": code + "\n\n" + USER_PROMPT},
            ],
            temperature=0.2,
        )

        new_code = response.choices[0].message.content.strip()

        # Clean up potential markdown formatting (GPT safety)
        if new_code.startswith("```"):
            new_code = new_code.split("```")[-2].strip()

        # Append the main directly to the existing file
        with open(file_path, "a") as f:
            f.write("\n\n" + new_code)

        print(f"✅ Appended main() to {file_path}")

    except Exception as e:
        print(f"❌ Error processing {file_path}: {e}")

# ======= MAIN LOOP =======
if __name__ == "__main__":
    for subfolder in SUBFOLDERS:
        folder_path = BASE_DIR / subfolder
        for root, _, files in os.walk(folder_path):
            for filename in files:
                if filename.endswith(".py"):
                    process_file(Path(root) / filename)

    print("🎯 All files updated successfully — mains appended in place!")
