import os
import json
import time
import requests
from datetime import datetime
import logging
import csv
# ------------------ Globals ------------------

# Load cookies and CSRF token from environment
COOKIES = os.getenv("LEETCODE_COOKIES", "")
CSRF_TOKEN = os.getenv("LEETCODE_CSRF_TOKEN", "")

os.makedirs("judge_results", exist_ok=True)

    # # Ensure header exists once
    # if not os.path.exists(JUDGE_CSV_FILE):
    #     with open(JUDGE_CSV_FILE, "w", newline="", encoding="utf-8") as f:
    #         writer = csv.writer(f)
    #         writer.writerow(["title", "title_slug", "model", "correct", "verdict", "solution_file"])

HEADERS = {
    "Content-Type": "application/json",
    "Cookie": COOKIES,
    "X-CSRFToken": CSRF_TOKEN,
    "Referer": "https://leetcode.com",
    "Origin": "https://leetcode.com",
    "User-Agent": "Mozilla/5.0"
}



def get_judge_csv_file(difficulty):
    judge_dir = os.path.join("judge_results", difficulty.lower())
    os.makedirs(judge_dir, exist_ok=True)
    return os.path.join(judge_dir, f"judge_results_{difficulty.lower()}.csv")

# ------------------ Core LeetCode functions ------------------

def get_question_id_from_slug(problem_url):
    slug = problem_url.rstrip("/").split("/")[-1]
    query = {
        "operationName": "questionData",
        "variables": {"titleSlug": slug},
        "query": """
        query questionData($titleSlug: String!) {
          question(titleSlug: $titleSlug) {
            questionId
          }
        }
        """
    }
    try:
        response = requests.post("https://leetcode.com/graphql", json=query, headers=HEADERS)
        data = response.json()
        question = data.get("data", {}).get("question")
        if question:
            return question["questionId"]
        else:
            print(f"⚠️ Could not retrieve questionId for {problem_url}")
            return None
    except Exception as e:
        print(f"Error fetching questionId: {e}")
        return None


def send_leetcode_check(url, cookies, csrf_token, referer):
    """Check LeetCode submission status with correct headers."""
    import logging, requests

    try:
        # 🔧 Normalize cookie string
        cookies = "; ".join([c.strip() for c in cookies.split(";") if c.strip()])

        # 🔧 Ensure csrftoken matches
        if f"csrftoken={csrf_token}" not in cookies:
            raise ValueError("csrftoken in cookies does not match LEETCODE_CSRF_TOKEN")

        headers = {
            "Content-Type": "application/json",
            "Cookie": cookies,
            "X-CSRFToken": csrf_token,
            "Referer": referer,
            "Origin": "https://leetcode.com",
            "User-Agent": "Mozilla/5.0"
        }

        res = requests.get(url, headers=headers)
        res.raise_for_status()
    except Exception as ex:
        logging.error(f"Generated an exception in check: {ex}")
        return -1, ex
    return 0, res.json()




def send_leetcode_submit(url, req_data, cookies, csrf_token, problem_url):
    """Submit solution to LeetCode with correct headers and sanitized cookies."""
    import json, logging, requests

    try:
        # 🔧 Normalize cookie string
        cookies = "; ".join([c.strip() for c in cookies.split(";") if c.strip()])

        # 🔧 Ensure csrftoken matches
        if f"csrftoken={csrf_token}" not in cookies:
            raise ValueError("csrftoken in cookies does not match LEETCODE_CSRF_TOKEN")

        # 🔧 Headers with correct casing
        headers = {
            "Content-Type": "application/json",
            "Cookie": cookies,
            "X-CSRFToken": csrf_token,
            "Referer": problem_url,   # full problem URL
            "Origin": "https://leetcode.com",
            "User-Agent": "Mozilla/5.0"
        }

        # 🔧 Ensure question_id is string
        if isinstance(req_data, str):
            req_data = json.loads(req_data)
        if "question_id" in req_data:
            req_data["question_id"] = str(req_data["question_id"])
        req_data.setdefault("judge_type", "large")

        res = requests.post(url, json=req_data, headers=headers)
        res.raise_for_status()
    except Exception as ex:
        logging.error(f"Generated an exception in submit: {ex}")
        return -1, ex
    return 0, res.json()


# ------------------ Main submission function ------------------



# ------------------ Main submission function ------------------
def submit_to_leetcode(solution_file, problem_url, cookies=None, csrf_token=None):
    """
    Submit a solution file to LeetCode.
    Handles both full URLs (https://leetcode.com/problems/slug/) and raw slugs ("slug").
    """
    import os
    import json
    import time
    import requests

    if not problem_url:
        print("❌ No problem URL or slug provided for submission")
        return None

    # 🔧 Auto-convert slug → full URL if missing scheme
    if not problem_url.startswith("http"):
        problem_url = f"https://leetcode.com/problems/{problem_url.strip('/')}/"

    # Use cookies/csrf_token from env if not provided
    if not cookies:
        cookies = os.getenv("LEETCODE_COOKIES")
    if not csrf_token:
        csrf_token = os.getenv("LEETCODE_CSRF_TOKEN")

    if not cookies or not csrf_token:
        print("❌ Missing LeetCode cookies or CSRF token.")
        return None

    # Normalize cookies
    cookies = "; ".join([c.strip() for c in cookies.split(";") if c.strip()])

    # Ensure csrftoken is present and matches
    if f"csrftoken={csrf_token}" not in cookies:
        print("❌ csrftoken in cookies does not match LEETCODE_CSRF_TOKEN")
        return None

    # Read the solution code
    with open(solution_file, "r", encoding="utf-8") as f:
        code = f.read()

    # Extract slug from URL for questionId lookup
    slug = problem_url.rstrip("/").split("/")[-1]
    question_id = get_question_id_from_slug(problem_url)
    if not question_id:
        print(f"❌ Skipping submission: Could not fetch questionId for {slug}")
        return

    # Build submission data
    submission_data = {
        "lang": "python3",
        "question_id": str(question_id),
        "typed_code": code
    }

    submit_url = f"https://leetcode.com/problems/{slug}/submit/"

    # Send submission
    ret, resp = send_leetcode_submit(submit_url, submission_data, cookies, csrf_token, problem_url)
    if ret != 0:
        print("❌ Submission request failed!")
        return None

    submission_id = resp.get("submission_id")
    if not submission_id:
        print("❌ No submission ID returned!")
        return None

    # Poll for results
    for _ in range(60):
        check_url = f"https://leetcode.com/submissions/detail/{submission_id}/check/"
        ret, check_resp = send_leetcode_check(check_url, cookies, csrf_token, problem_url)
        if ret != 0:
            print("❌ Failed to check submission status")
            return None
        if check_resp.get("state") == "SUCCESS":
            print(f"✅ Submission complete: {check_resp.get('status_msg', 'Unknown')}")
            return check_resp
        time.sleep(1)

    print("⏰ Timeout waiting for results")
    return None


# ------------------ Save judge verdict ------------------


# ------------------ Save judge verdict ------------------
def save_judge_result_csv(problem_data, model, solution_file, judge_resp):
    title = problem_data.get("title", "Unknown Problem")
    slug = problem_data.get("title_slug", "unknown-slug")
    difficulty = problem_data.get("difficulty", "Unknown")
    verdict = judge_resp.get("status_msg", "Unknown")
    correct = "Accepted" in verdict
    question_id = problem_data.get("id", "Unknown")   # 👈 grab ID

    # Pick the right CSV file per difficulty
    csv_file = get_judge_csv_file(difficulty)
    file_exists = os.path.isfile(csv_file)

    fieldnames = [
        "title",
        "title_slug",
        "question_id",   # 👈 added
        "difficulty",
        "model",
        "solution_file",
        "verdict",
        "correct"
    ]

    with open(csv_file, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "title": title,
            "title_slug": slug,
            "question_id": question_id,   # 👈 saved
            "difficulty": difficulty,
            "model": model,
            "solution_file": solution_file,
            "verdict": verdict,
            "correct": correct
        })

    print(f"📝 Logged to CSV: {title} | ID {question_id} | {difficulty} | {model} | {verdict}")




def append_judge_csv(problem_title, problem_slug, model, judge_resp):
    os.makedirs("judge_results", exist_ok=True)
    file_exists = os.path.isfile(JUDGE_CSV_FILE)

    verdict = judge_resp.get("status_msg", "Unknown")
    correctness = "Correct" if verdict == "Accepted" else "Incorrect"

    with open(JUDGE_CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Title", "Title Slug", "Model", "Correctness", "Verdict"])
        writer.writerow([problem_title, problem_slug, model, correctness, verdict])

    print(f"📑 Logged result to CSV: {JUDGE_CSV_FILE}")



# ------------------ Optional CLI wrapper ------------------

def ask_leetcode_submission(solutions, problem_data):
    problem_title = problem_data.get("title", "Unknown Problem")
    problem_url = problem_data.get("url")

    print("\nAvailable solutions:")
    for idx, model in enumerate(solutions, 1):
        print(f"{idx}. {model}: {solutions[model]['filename']}")
    print(f"{len(solutions)+1}. Submit ALL solutions")
    print(f"{len(solutions)+2}. Skip submission")

    try:
        choice = int(input(f"Enter choice (1-{len(solutions)+2}): ").strip())
    except ValueError:
        print("❌ Invalid choice. Skipping submission.")
        return

    if choice == len(solutions) + 2:
        print("⏭️  Skipping submission as requested.")
        return

    elif choice == len(solutions) + 1:
        # ✅ Submit ALL solutions sequentially
        for model, info in solutions.items():
            file = info["filename"]
            while True:
                print(f"\n📤 Submitting {file} for {problem_title} ...")
                result = submit_to_leetcode(file, problem_url)
                if result:
                    save_judge_result_csv(problem_data, model, file, result)
                    break
                else:
                    retry = input("❌ Submission failed. Do you want to try again? (y/n): ").strip().lower()
                    if retry != "y":
                        break
    else:
        # ✅ Submit a single solution
        if 1 <= choice <= len(solutions):
            model = list(solutions.keys())[choice - 1]
            file = solutions[model]["filename"]
            while True:
                print(f"\n📤 Submitting {file} for {problem_title} ...")
                result = submit_to_leetcode(file, problem_url)
                if result:
                    save_judge_result_csv(problem_data, model, file, result)
                    break
                else:
                    retry = input("❌ Submission failed. Do you want to try again? (y/n): ").strip().lower()
                    if retry != "y":
                        break
        else:
            print("❌ Invalid choice. Skipping submission.")




def normalize_cookies(cookies: str) -> str:
    if not cookies:
        return cookies
    # Replace LEETCODE_SESSION with sessionid (LeetCode expects sessionid)
    cookies = cookies.replace("LEETCODE_SESSION", "sessionid")
    return cookies


# Standalone utility
def submit_file_to_leetcode(solution_file, problem_url, cookies=None, csrf_token=None):
    return submit_to_leetcode(solution_file, problem_url, cookies=cookies, csrf_token=csrf_token)
