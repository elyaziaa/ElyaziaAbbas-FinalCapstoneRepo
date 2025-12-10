import os
import json
import time
from datetime import datetime
from openai import OpenAI
import os
from dotenv import load_dotenv

# 👇 make sure to load before client init
load_dotenv(dotenv_path="/Users/admin/Desktop/Elyazia/testing/.env")

# now the key is available
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ==========================================================
# ⚙️ CONFIGURATION
# ==========================================================
BASE_DIR = "/Users/admin/Desktop/Elyazia/testing/EE1"
PROMPT_OUTPUT_BASE = os.path.join(BASE_DIR, "prompts", "energy-efficient")
SOLUTIONS_OUTPUT_BASE = os.path.join(BASE_DIR, "solutions", "energy-efficient")
INPUT_DIRS = {
    "easy": os.path.join(BASE_DIR, "easy_questions"),
    "medium": os.path.join(BASE_DIR, "medium_questions"),
    "hard": os.path.join(BASE_DIR, "hard_questions"),
}

# Initialize OpenAI client (API key should be in your .env)
client = OpenAI()

# ==========================================================
# 🧩 HELPERS
# ==========================================================
def make_dir(path):
    os.makedirs(path, exist_ok=True)
    return path

def sanitize_filename(name):
    for c in r" <>:\"/\|?*":
        name = name.replace(c, "_")
    return name

def read_json(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

# ==========================================================
# 🧠 PROMPT CREATION
# ==========================================================
def build_prompt(data):
    problem_title = data.get("title") or data.get("name") or "Unknown Problem"
    description = data.get("description") or data.get("content") or data.get("problem_statement") or ""

    # --- Examples ---
    examples_data = data.get("examples") or data.get("sampleTestCases") or []
    if isinstance(examples_data, list):
        examples = "\n".join(
            f"**Example {i+1}:**\n\n**Input:** {ex.get('input', '')}\n\n**Output:** {ex.get('output', '')}\n\n**Explanation:** {ex.get('explanation', '')}\n"
            for i, ex in enumerate(examples_data)
        )
    else:
        examples = str(examples_data)

    # --- Constraints ---
    constraints_data = data.get("constraints") or data.get("limits") or ""
    if isinstance(constraints_data, list):
        constraints = "\n".join(f"* `{c}`" for c in constraints_data)
    else:
        constraints = constraints_data

    # --- Function name ---
    func_name = data.get("function_name") or "solve"

    prompt_text = f"""Hello, this is a coding interview. You will be given:
* A problem statement (with sample test cases if available).
* A starter code snippet (with fixed function signatures).

Please write your solution in the Python programming language. Your code must:
* Solve the problem fully and correctly.
* Pass all provided sample test cases.
* Be **energy-efficient**: choose asymptotically optimal algorithms whenever possible,
  minimize memory, avoid extra copies/structures, and eliminate needless loops or imports.
* Assume large inputs and optimize for minimal CPU cycles and memory consumption.
* Follow good coding practices (clear logic, readable structure, efficient language use).

**Problem: {problem_title}**

{description}

{examples}

{constraints}

**VERIFICATION REQUIREMENT:**
Verify correctness on the provided examples and avoid brute force if more efficient methods exist.

Here is the code snippet, which you should expand with your solution:

class Solution(object):
    def {func_name}(self, nums):
        \"\"\"
        :type nums: List[int]
        :rtype: int
        \"\"\"

CRITICAL FORMATTING AND OUTPUT REQUIREMENTS:

* RESPOND WITH ONLY THE FINAL WORKING CODE
* MUST start with "class Solution:" (exactly as shown)
* ALL METHODS MUST BE INDENTED 4 SPACES INSIDE THE CLASS
* NO type hints like "List[int]" or "-> int" (use plain Python types)
* MUST include all necessary imports at the top (like "from math import gcd")
* NO explanations, descriptions, or commentary
* NO markdown formatting or code blocks
* NO additional text before or after the code
* JUST THE RAW EXECUTABLE PYTHON CODE
"""
    return problem_title, prompt_text, func_name

# ==========================================================
# 🧠 SEND TO GPT
# ==========================================================
def generate_solution(prompt_text, model_name):
    try:
        print(f"💬 Sending to {model_name}...")
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt_text}],
            temperature=0.2,
        )
        code = response.choices[0].message.content.strip()
        return code
    except Exception as e:
        print(f"❌ Error with {model_name}: {e}")
        return None

# ==========================================================
# 🚀 MAIN PIPELINE
# ==========================================================
def process_all():
    for difficulty, input_dir in INPUT_DIRS.items():
        prompt_dir = make_dir(os.path.join(PROMPT_OUTPUT_BASE, difficulty))
        solutions_dir = make_dir(os.path.join(SOLUTIONS_OUTPUT_BASE, difficulty))
        print(f"\n=== Processing {difficulty.upper()} questions ===")

        for filename in os.listdir(input_dir):
            if not filename.endswith(".json"):
                continue

            data = read_json(os.path.join(input_dir, filename))
            problem_title, prompt_text, func_name = build_prompt(data)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_title = sanitize_filename(problem_title.replace(" ", "_"))

            # Save prompt .txt
            prompt_path = os.path.join(prompt_dir, f"{safe_title}_{timestamp}.txt")
            with open(prompt_path, "w", encoding="utf-8") as f:
                f.write(prompt_text)
            print(f"📝 Prompt saved: {prompt_path}")

            # Send to GPT-3.5-turbo and GPT-4o
            for model in ["gpt-3.5-turbo", "gpt-4o"]:
                code = generate_solution(prompt_text, model)
                if not code:
                    continue

                model_dir = make_dir(os.path.join(solutions_dir, model))
                out_path = os.path.join(model_dir, f"{model}_{safe_title}_{timestamp}.py")
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(code)
                print(f"✅ {model} solution saved: {out_path}")

            time.sleep(2)  # small delay between prompts

    print("\n🎯 All prompts processed and solutions generated.")

# ==========================================================
# 🏁 RUN
# ==========================================================
if __name__ == "__main__":
    print("🚀 Starting Prompt Generator + Dual-Model Sender")
    process_all()
    print("✅ Done.")
