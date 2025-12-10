import os
import re
import time
import csv
import random
import requests
from dotenv import load_dotenv

# ==========================================================
# 🔧 Load environment
# ==========================================================
load_dotenv()
COOKIES = os.getenv("LEETCODE_COOKIES", "")
CSRF_TOKEN = os.getenv("LEETCODE_CSRF_TOKEN", "")

BASE = "/Users/admin/Desktop/Elyazia/testing/EE1"
SOLUTIONS_ROOT = os.path.join(BASE, "solutions", "energy-efficient")
RESULTS_BASE = os.path.join(BASE, "judge_results")

HEADERS = {
    "Content-Type": "application/json",
    "Cookie": COOKIES,
    "X-CSRFToken": CSRF_TOKEN,
    "Referer": "https://leetcode.com",
    "Origin": "https://leetcode.com",
    "User-Agent": "Mozilla/5.0"
}

# ==========================================================
# ⚙️ Helpers
# ==========================================================
def ensure_dirs():
    for diff in ["easy", "medium", "hard"]:
        os.makedirs(os.path.join(RESULTS_BASE, diff), exist_ok=True)

def normalize_cookies(cookies: str) -> str:
    if not cookies:
        return cookies
    return "; ".join([c.strip() for c in cookies.split(";") if c.strip()])

def clean_slug_from_filename(filename):
    """Remove prefixes/timestamps and normalize to a valid LeetCode slug."""
    name = os.path.basename(filename).replace(".py", "")
    name = re.sub(r"^(gpt[-_]?4o|gpt[-_]?3\.?5[-_]?turbo|gpt35turbo)[-_]?", "", name, flags=re.IGNORECASE)
    name = re.sub(r"_[0-9]{8}_[0-9]{6}$", "", name)
    slug = name.replace("_", "-").lower().strip("-")
    return slug

def title_case_from_slug(slug):
    """Convert slug to title case name."""
    return " ".join(w.capitalize() for w in slug.split("-"))

def get_question_id_from_slug(slug):
    query = {
        "operationName": "questionData",
        "variables": {"titleSlug": slug},
        "query": """
        query questionData($titleSlug: String!) {
          question(titleSlug: $titleSlug) {
            questionId
            title
            difficulty
          }
        }
        """
    }
    try:
        r = requests.post("https://leetcode.com/graphql", json=query, headers=HEADERS)
        r.raise_for_status()
        data = r.json()
        return data.get("data", {}).get("question")
    except Exception as e:
        print(f"⚠️ Error fetching questionId for {slug}: {e}")
        return None

def send_leetcode_submit(problem_url, req_data):
    try:
        headers = HEADERS.copy()
        headers["Cookie"] = normalize_cookies(COOKIES)
        submit_url = problem_url.rstrip("/") + "/submit/"
        r = requests.post(submit_url, json=req_data, headers=headers)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.HTTPError as e:
        print(f"❌ Submission error: {e}")
        return None

def send_leetcode_check(submission_id, problem_url):
    url = f"https://leetcode.com/submissions/detail/{submission_id}/check/"
    headers = HEADERS.copy()
    headers["Cookie"] = normalize_cookies(COOKIES)
    for _ in range(30):  # ~60 seconds total
        try:
            res = requests.get(url, headers=headers)
            res.raise_for_status()
            data = res.json()
            if data.get("state") == "SUCCESS":
                return data
        except Exception:
            pass
        time.sleep(2)
    return None

# ==========================================================
# 🧠 Submission
# ==========================================================
def submit_solution(file_path):
    base = os.path.basename(file_path)
    if "gpt-4o" in file_path:
        model = "gpt4o"
    elif "gpt-3.5-turbo" in file_path:
        model = "gpt35"
    else:
        model = "unknown"

    if "/easy/" in file_path:
        difficulty = "Easy"
    elif "/medium/" in file_path:
        difficulty = "Medium"
    elif "/hard/" in file_path:
        difficulty = "Hard"
    else:
        difficulty = "Unknown"

    slug = clean_slug_from_filename(base)
    problem_url = f"https://leetcode.com/problems/{slug}/"
    print(f"\n📤 Submitting {base} ({model}, {difficulty}) → {problem_url}")

    question = get_question_id_from_slug(slug)
    if not question:
        print(f"⚠️ Skipping: could not fetch question_id for {slug}")
        question_id = "Unknown"
        title = title_case_from_slug(slug)
    else:
        question_id = question.get("questionId", "Unknown")
        title = question.get("title") or title_case_from_slug(slug)

    with open(file_path, "r", encoding="utf-8") as f:
        code = f.read()

    payload = {"lang": "python3", "question_id": str(question_id), "typed_code": code}
    resp = send_leetcode_submit(problem_url, payload)
    if not resp or "submission_id" not in resp:
        print("❌ Submission failed.")
        return None, difficulty

    sid = resp["submission_id"]
    print(f"⏳ Waiting for verdict (submission_id={sid})...")
    result = send_leetcode_check(sid, problem_url)

    if not result:
        print(f"❌ No result for {slug}")
        return None, difficulty

    verdict = result.get("status_msg", "Unknown")
    correct = verdict == "Accepted"
    print(f"🧾 {title} | {model} | {verdict}")

    row = {
        "title": title,
        "title_slug": slug,
        "question_id": question_id,
        "difficulty": difficulty,
        "model": model,
        "solution_file": os.path.abspath(file_path),
        "verdict": verdict,
        "correct": correct
    }

    # Avoid rate limit
    sleep_time = random.uniform(6, 10)
    print(f"😴 Cooling down for {sleep_time:.1f}s...")
    time.sleep(sleep_time)

    return row, difficulty

# ==========================================================
# 💾 Save CSVs
# ==========================================================
def save_to_csv(rows, csv_path):
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    exists = os.path.exists(csv_path)
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        fieldnames = ["title","title_slug","question_id","difficulty","model","solution_file","verdict","correct"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not exists:
            writer.writeheader()
        writer.writerows(rows)
    print(f"✅ Saved {len(rows)} results → {csv_path}")

# ==========================================================
# 🚀 Main
# ==========================================================
def run_all():
    ensure_dirs()
    results = {"Easy": [], "Medium": [], "Hard": []}

    for difficulty in ["easy", "medium", "hard"]:
        for model_folder in ["gpt-4o", "gpt-3.5-turbo"]:
            folder = os.path.join(SOLUTIONS_ROOT, difficulty, model_folder)
            if not os.path.exists(folder):
                continue
            files = [os.path.join(dp, f) for dp, _, fs in os.walk(folder) for f in fs if f.endswith(".py")]
            if not files:
                continue

            print(f"\n=== Submitting {len(files)} files from {folder} ===")
            for path in files:
                row, diff = submit_solution(path)
                if row:
                    results[diff].append(row)

            # cooldown between model folders
            print("🕒 Cooling 30s between model folders...")
            time.sleep(30)

    # Save CSVs
    for diff, rows in results.items():
        if rows:
            csv_path = os.path.join(RESULTS_BASE, diff.lower(), f"judge_results_{diff.lower()}.csv")
            save_to_csv(rows, csv_path)

    # Summary
    print("\n📊 Summary:")
    for diff, rows in results.items():
        total = len(rows)
        accepted = sum(1 for r in rows if r["correct"])
        if total:
            print(f"  • {diff}: {accepted}/{total} Accepted")
    print("\n✅ All submissions processed.")

# ==========================================================
if __name__ == "__main__":
    print("🚀 Starting LeetCode Judge Sender (easy + medium + hard)")
    run_all()
