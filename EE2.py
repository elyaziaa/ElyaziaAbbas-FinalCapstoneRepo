import os
import re
import difflib
from datetime import datetime
from dotenv import load_dotenv
import openai
import time
import random
import os
import re
from datetime import datetime

# ==========================================================
# OPTIONAL: IMPORT JUDGE SUBMISSION UTILITIES
# ==========================================================
try:
    from leetcode_submission import submit_to_leetcode, save_judge_result_csv
    JUDGE_AVAILABLE = True
except ImportError:
    JUDGE_AVAILABLE = False
    print("⚠️ leetcode_submission.py not found — submissions disabled.")

# ==========================================================
# CONFIGURATION
# ==========================================================
EE1_EASY = "/Users/admin/Desktop/Elyazia/testing/EE1/prompts/energy-efficient/easy"
EE1_MEDIUM = "/Users/admin/Desktop/Elyazia/testing/EE1/prompts/energy-efficient/medium"
SOL_EASY = "/Users/admin/Desktop/Elyazia/testing/EE2/Correct_Solutions/easy"
SOL_MEDIUM = "/Users/admin/Desktop/Elyazia/testing/EE2/Correct_Solutions/medium"
EE2_PROMPTS_BASE = "/Users/admin/Desktop/Elyazia/testing/EE2/prompts/energy-efficient"
EE2_SOLUTIONS_BASE = "/Users/admin/Desktop/Elyazia/testing/EE2/solutions/energy-efficient"
EE2_JUDGE_DIR = "/Users/admin/Desktop/Elyazia/testing/EE2/judge_results/energy-efficient"

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

os.makedirs(os.path.join(EE2_JUDGE_DIR, "easy"), exist_ok=True)
os.makedirs(os.path.join(EE2_JUDGE_DIR, "medium"), exist_ok=True)

# ==========================================================
# PROMPT GENERATION UTILITIES
# ==========================================================
def normalize(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

def clean_title(raw_title):
    """Convert underscored filenames into readable titles."""
    title = re.sub(r"_\d{8}_\d{6}", "", raw_title)
    title = re.sub(r"[_\-]+", " ", title)
    return title.strip().title()

def find_correct_solutions(problem_name, difficulty):
    base_dir = SOL_EASY if difficulty == "easy" else SOL_MEDIUM
    target = normalize(problem_name)
    best_35, best_4o = None, None
    best_35_ratio, best_4o_ratio = 0, 0

    for root, _, files in os.walk(base_dir):
        for file in files:
            if not file.endswith(".py"):
                continue
            path = os.path.join(root, file)
            score = difflib.SequenceMatcher(None, target, normalize(file)).ratio()
            if "gpt35" in file.lower() and score > best_35_ratio:
                best_35, best_35_ratio = path, score
            elif "gpt4o" in file.lower() and score > best_4o_ratio:
                best_4o, best_4o_ratio = path, score

    if best_35_ratio < 0.45: best_35 = None
    if best_4o_ratio < 0.45: best_4o = None
    return best_35, best_4o

def build_prompt(original_prompt, solution_path, model_name):
    try:
        with open(solution_path, "r") as f:
            code = f.read()
    except Exception as e:
        code = f"# ⚠️ Could not read {solution_path}: {e}"

    header = (
        f"### Energy-Efficient Code Optimization Task ({model_name.upper()} version)\n\n"
        "You are given the **problem description** and its **correct working solution** below.\n\n"
        f"Access the correct solution file at:\n`{solution_path}`\n\n"
        "Your task:\n"
        "- Make the code as **energy efficient as possible** without changing its output.\n"
        "- You may optimize algorithms, memory usage, and logic flow.\n"
        "- Preserve correctness and readability.\n\n"
        "---\n\n"
        "### Correct Solution Code\n"
        "```python\n"
        f"{code.strip()}\n"
        "```\n\n"
        "### Problem Description\n\n"
    )
    return header + original_prompt

def process_folder(src_folder, difficulty):
    for filename in os.listdir(src_folder):
        if not filename.endswith(".txt"):
            continue
        src_path = os.path.join(src_folder, filename)
        with open(src_path, "r") as f:
            original_prompt = f.read()
        problem_name = os.path.splitext(filename)[0]
        gpt35_path, gpt4o_path = find_correct_solutions(problem_name, difficulty)

        if not gpt35_path and not gpt4o_path:
            print(f"⚠️ No GPT3.5 or GPT4o solution found for {problem_name}")
            continue

        dest_base = os.path.join(EE2_PROMPTS_BASE, difficulty, problem_name)
        os.makedirs(dest_base, exist_ok=True)

        if gpt35_path:
            dir35 = os.path.join(dest_base, "gpt35")
            os.makedirs(dir35, exist_ok=True)
            out35 = os.path.join(dir35, f"{problem_name}_gpt35.txt")
            with open(out35, "w") as f:
                f.write(build_prompt(original_prompt, gpt35_path, "gpt3.5"))
            print(f"✅ Created GPT-3.5 prompt for {problem_name}")

        if gpt4o_path:
            dir4o = os.path.join(dest_base, "gpt4o")
            os.makedirs(dir4o, exist_ok=True)
            out4o = os.path.join(dir4o, f"{problem_name}_gpt4o.txt")
            with open(out4o, "w") as f:
                f.write(build_prompt(original_prompt, gpt4o_path, "gpt4o"))
            print(f"✅ Created GPT-4o prompt for {problem_name}")

# ==========================================================
# LLM SOLUTION GENERATION
# ==========================================================
def send_to_llm(prompt, model):
    try:
        print(f"🚀 Sending to {model} ...")
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        code = response.choices[0].message.content.strip()
        if code.startswith("```"):
            lines = code.split("\n")
            lines = [l for l in lines if not l.strip().startswith("```")]
            code = "\n".join(lines)
        print(f"✅ Received solution from {model}")
        return code
    except Exception as e:
        print(f"❌ Error sending to {model}: {e}")
        return None
def ensure_judge_dirs():
    """Always recreate judge_results directory dynamically."""
    base = EE2_JUDGE_DIR
    for sub in ["easy", "medium"]:
        os.makedirs(os.path.join(base, sub), exist_ok=True)

def submit_all_solutions():
    if not JUDGE_AVAILABLE:
        print("⚠️ LeetCode submission module not available.")
        return

    # ✅ recreate folders dynamically
    ensure_judge_dirs()

    for difficulty in ["easy", "medium"]:
        diff_dir = os.path.join(EE2_SOLUTIONS_BASE, difficulty)
        if not os.path.exists(diff_dir):
            continue

        for problem_folder in os.listdir(diff_dir):
            problem_path = os.path.join(diff_dir, problem_folder)
            if not os.path.isdir(problem_path):
                continue

            for model_folder in os.listdir(problem_path):
                model_path = os.path.join(problem_path, model_folder)
                if not os.path.isdir(model_path):
                    continue

                for file in os.listdir(model_path):
                    if not file.endswith(".py"):
                        continue

                    solution_file = os.path.join(model_path, file)
                    print(f"\n📤 Submitting {solution_file} ({difficulty}, {problem_folder}, {model_folder}) ...")

                    # --- Normalize slug from folder name ---
                    slug = re.sub(r"(_\d{8}_\d{6})$", "", problem_folder)
                    slug = re.sub(r"[^a-zA-Z0-9 ]", " ", slug)
                    slug = re.sub(r"\s+", "-", slug.strip().lower())
                    print(f"🧩 Using slug: {slug}")

                    try:
                        result = submit_to_leetcode(solution_file, slug)
                    except Exception as e:
                        # Handle rate limit (429)
                        if "429" in str(e):
                            wait = random.randint(5, 15)
                            print(f"⚠️ Rate limit hit. Waiting {wait}s before retry...")
                            time.sleep(wait)
                            try:
                                result = submit_to_leetcode(solution_file, slug)
                            except Exception as e2:
                                print(f"❌ Submission failed again: {e2}")
                                result = None
                        else:
                            print(f"❌ Submission failed: {e}")
                            result = None

                    # ✅ Log results if available
                    if result:
                        problem_data = {
                            "title": clean_title(problem_folder),
                            "title_slug": slug,
                            "difficulty": difficulty.capitalize()
                        }
                        save_judge_result_csv(problem_data, model_folder, solution_file, result)
                    else:
                        print(f"⚠️ No result returned for {solution_file}")

                    # 💤 small random delay between submissions
                    delay = random.uniform(3, 7)
                    print(f"⏳ Waiting {delay:.1f}s before next submission...")
                    time.sleep(delay)

    print("\n✅ All submissions complete! Results saved under EE2/judge_results/energy-efficient/")
def save_solution(code, difficulty, problem_name, model_name):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    dest_dir = os.path.join(EE2_SOLUTIONS_BASE, difficulty, problem_name, model_name)
    os.makedirs(dest_dir, exist_ok=True)
    filename = f"{model_name}_{problem_name}_{timestamp}.py"
    full_path = os.path.join(dest_dir, filename)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(code)
    print(f"💾 Saved solution to {full_path}")
    return full_path

def send_all_prompts_to_llm():
    for difficulty in ["easy", "medium"]:
        base_path = os.path.join(EE2_PROMPTS_BASE, difficulty)
        if not os.path.exists(base_path):
            continue
        for problem in os.listdir(base_path):
            problem_path = os.path.join(base_path, problem)
            if not os.path.isdir(problem_path):
                continue
            for model_folder in os.listdir(problem_path):
                model_path = os.path.join(problem_path, model_folder)
                if not os.path.isdir(model_path):
                    continue
                if "gpt35" in model_folder.lower():
                    model = "gpt-3.5-turbo"
                elif "gpt4o" in model_folder.lower():
                    model = "gpt-4o"
                else:
                    continue
                for file in os.listdir(model_path):
                    if not file.endswith(".txt"):
                        continue
                    with open(os.path.join(model_path, file), "r", encoding="utf-8") as f:
                        prompt = f.read()
                    print(f"\n📄 Processing: {file} ({difficulty}, {problem}, {model})")
                    code = send_to_llm(prompt, model)
                    if code:
                        save_solution(code, difficulty, problem, model_folder)
                    else:
                        print(f"⚠️ No code returned for {file}")
    print("\n🎯 All prompts processed and solutions saved!")

# ==========================================================
# SUBMISSION TO LEETCODE (IMPROVED)
# ==========================================================

# ==========================================================
# MAIN PROGRAM FLOW
# ==========================================================
def main():
    print("\n========================================")
    print("ENERGY-EFFICIENT PROMPT PIPELINE")
    print("========================================")
    print("1. Generate dual prompts only")
    print("2. Generate + Send to LLMs")
    print("3. Submit saved solutions to LeetCode")
    print("========================================")
    choice = input("Enter your choice (1, 2, or 3): ").strip()

    if choice == "1":
        process_folder(EE1_EASY, "easy")
        process_folder(EE1_MEDIUM, "medium")
        print("\n✅ Dual prompts generated successfully.")
    elif choice == "2":
        process_folder(EE1_EASY, "easy")
        process_folder(EE1_MEDIUM, "medium")
        print("\n✅ Dual prompts generated. Now sending to LLMs...")
        send_all_prompts_to_llm()
    elif choice == "3":
        print("\n⚡ Submitting all saved solutions to LeetCode...")
        submit_all_solutions()
    else:
        print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
