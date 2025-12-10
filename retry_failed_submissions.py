import os
import time
import csv
import requests
from pathlib import Path
from leetcode_tool import submit_to_leetcode

# =============================
# CONFIG
# =============================
SOLUTIONS_DIR = "solutions/energy-efficient"
RESULTS_DIR = "judge_results/energy-efficient"
RETRY_LOG = "judge_results/retry_log.csv"
MAX_RETRIES = 3

# =============================
# IMPORT YOUR REAL SUBMIT
# =============================
from leetcode_submit import submit  # uses your existing judge submission logic

# =============================
# HELPERS
# =============================

def load_accepted_problems():
    """Load already accepted problems from judge_results_energy.csv files"""
    accepted = set()
    for root, _, files in os.walk(RESULTS_DIR):
        for f in files:
            if f.endswith(".csv"):
                with open(os.path.join(root, f), newline="") as csvfile:
                    reader = csv.DictReader(csvfile)
                    for row in reader:
                        if row.get("verdict") == "Accepted":
                            accepted.add(row["title_slug"])
    return accepted

def extract_slug_from_filename(fname: str) -> str:
    """Extract a clean slug from filename"""
    base = Path(fname).stem  # remove .py
    parts = base.split("_")

    # Drop model prefix
    if parts[0].startswith("gpt"):
        parts = parts[1:]

    # Drop timestamp (last two parts are date + time)
    if len(parts) > 2:
        parts = parts[:-2]

    slug = "-".join(p.lower() for p in parts)
    return slug.strip("-")

def exponential_backoff_retry(slug, file_path, model):
    """Wrapper around submit() with retries for 429"""
    delay = 5
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            return submit(slug, file_path, model)  # 🔥 use your real submit
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:  # Too Many Requests
                print(f"⚠️ Rate limit hit. Sleeping {delay}s before retry...")
                time.sleep(delay)
                delay *= 2
            else:
                raise
    raise RuntimeError("Max retries exceeded")

def log_result(file_path, slug, model, verdict):
    """Append results to retry_log.csv"""
    exists = os.path.exists(RETRY_LOG)
    with open(RETRY_LOG, "a", newline="") as csvfile:
        fieldnames = ["file", "slug", "model", "verdict"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        if not exists:
            writer.writeheader()
        writer.writerow({
            "file": file_path,
            "slug": slug,
            "model": model,
            "verdict": verdict
        })

# =============================
# MAIN RETRY LOOP
# =============================

def retry_failed_submissions():
    accepted = load_accepted_problems()
    print(f"Loaded {len(accepted)} already accepted problems, skipping them.")

    for root, _, files in os.walk(SOLUTIONS_DIR):
        for f in files:
            if not f.endswith(".py"):
                continue

            file_path = os.path.join(root, f)
            slug = extract_slug_from_filename(f)

            if slug in accepted:
                continue  # already accepted

            # detect model from filename
            model = "unknown"
            if "gpt-4o" in f:
                model = "gpt-4o"
            elif "gpt-3.5-turbo" in f:
                model = "gpt-3.5-turbo"

            print(f"\n📤 Retrying submission: {file_path} (slug={slug}, model={model})")

            try:
                verdict = exponential_backoff_retry(slug, file_path, model)
                print(f"✅ {model} → {verdict}")
                log_result(file_path, slug, model, verdict)

            except Exception as e:
                print(f"❌ Submission failed for {file_path}: {e}")
                log_result(file_path, slug, model, f"Error: {e}")

# =============================
# ENTRY POINT
# =============================

if __name__ == "__main__":
    retry_failed_submissions()
