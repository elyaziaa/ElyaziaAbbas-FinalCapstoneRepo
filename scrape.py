from datasets import load_dataset
import json
import csv
import os
from datasets import load_dataset

JUDGE_CSV_FILE = "judge_results.csv"
SEEN_PROBLEM_IDS = set()

def load_solved_slugs():
    solved_slugs, solved_ids = set(), set()
    if os.path.exists(JUDGE_CSV_FILE):
        with open(JUDGE_CSV_FILE, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                slug = row.get("title_slug") or row.get("Title Slug")
                qid = row.get("question_id")
                if slug:
                    solved_slugs.add(slug.strip())
                if qid and qid != "Unknown":
                    qid_str = str(qid).strip()
                    solved_ids.add(qid_str)
                    SEEN_PROBLEM_IDS.add(qid_str)   # ✅ now works
    print(f"📌 Loaded {len(solved_ids)} solved IDs into memory")
    return solved_slugs, solved_ids




def extract_python3_code(code_snippets):
    """
    Extract only the Python3 code snippet from the code_snippets array.
    
    Args:
        code_snippets: List of dictionaries with code and language info
        
    Returns:
        str: Python3 code snippet or None if not found
    """
    if not code_snippets:
        return None
    
    for snippet in code_snippets:
        if isinstance(snippet, dict) and snippet.get('lang') == 'python3':
            return snippet.get('code', '')
    
    # Fallback to regular python if python3 not found
    for snippet in code_snippets:
        if isinstance(snippet, dict) and snippet.get('lang') == 'python':
            return snippet.get('code', '')
    
    return None

def clean_python_code(code):
    """
    Clean Python code by removing type hints and docstrings.
    """
    if not code:
        return None
    
    import re
    
    # Remove type hints like ": List[int]" and "-> int"
    cleaned = re.sub(r':\s*List\[[^\]]+\]', '', code)
    cleaned = re.sub(r'\s*->\s*[^:]+:', ':', cleaned)
    
    # Remove docstrings
    cleaned = re.sub(r'"""\s*.*?\s*"""', '', cleaned, flags=re.DOTALL)
    
    # Clean up extra whitespace and empty lines
    lines = [line.rstrip() for line in cleaned.split('\n')]
    cleaned_lines = []
    for line in lines:
        if line.strip() or not cleaned_lines or cleaned_lines[-1].strip():
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines).strip()

def load_latest_free_problems(difficulty="Easy", n=1):
    print(f"Loading most recent {n} {difficulty} FREE problem(s) with Python3 code...")

    dataset = load_dataset("whiskwhite/leetcode-complete", split="train")
    solved_slugs, solved_ids = load_solved_slugs()

    def filter_conditions(example):
        if not (example['difficulty'] == difficulty and example['is_paid_only'] == False):
            return False
        for snippet in example.get('code_snippets', []):
            if isinstance(snippet, dict) and snippet.get('lang') == 'python3':
                return True
        return False

    filtered_problems = dataset.filter(filter_conditions)
    problems_list = list(filtered_problems)
    problems_list.sort(key=lambda x: x['created_at_approx'], reverse=True)

    results = []
    for problem in problems_list:
        qid = str(problem["id"])
        title = problem.get("title", "Unknown")

        # Debug: print what we're checking
        print(f"➡️ Checking {qid} - {title}")

        if problem["title_slug"] in solved_slugs:
            print(f"⏭️ Skipping {qid} ({title}) because slug already in solved_slugs")
            continue
        if qid in solved_ids:
            print(f"⏭️ Skipping {qid} ({title}) because ID already in solved_ids (CSV)")
            continue
        if qid in SEEN_PROBLEM_IDS:
            print(f"⏭️ Skipping {qid} ({title}) because ID already in SEEN_PROBLEM_IDS (memory)")
            continue



        python3_code = extract_python3_code(problem.get('code_snippets', []))
        cleaned_code = clean_python_code(python3_code) if python3_code else None
        problem_dict = dict(problem)
        problem_dict['python3_code'] = cleaned_code
        folder = os.path.join("scraped_problems", difficulty.lower())
        os.makedirs(folder, exist_ok=True)

        filename = os.path.join(folder, f"{difficulty.lower()}_free_problem_{len(results)+1}.json")
        save_problem_to_file(problem_dict, filename)
        results.append(problem_dict)
        SEEN_PROBLEM_IDS.add(qid)   # ensure ID is stored in memory
        print(f"✅ Saved {problem['title']} (ID {qid}) → {filename}")

        if len(results) >= n:
            break


    return results

    
def save_problem_to_file(problem, filename):
    if problem is None:
        print("No problem to save")
        return
    
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(problem, f, indent=2, ensure_ascii=False, default=str)
    print(f"Saved complete problem data to: {filename}")


def display_code_snippets_info(problem):
    """
    Display information about available code snippets.
    """
    code_snippets = problem.get('code_snippets', [])
    if code_snippets:
        print(f"\nAvailable code snippets ({len(code_snippets)} languages):")
        for snippet in code_snippets:
            if isinstance(snippet, dict):
                lang = snippet.get('lang', 'unknown')
                code_preview = snippet.get('code', '')[:50].replace('\n', ' ') + '...'
                print(f"  • {lang}: {code_preview}")

# Updated main function to filter for Easy instead of Medium
def scrape_latest_easy_problem():
    """
    Scrape the most recent Easy FREE problem from HuggingFace dataset.
    Returns the problem data dict or None if failed.
    """
    print("=" * 60)
    print("STEP 1: SCRAPING LATEST EASY LEETCODE PROBLEM")
    print("=" * 60)
    
    try:
        from datasets import load_dataset
    except ImportError:
        print("Error: 'datasets' library not installed.")
        print("Install with: pip install datasets")
        return None
    
    try:
        print("Loading LeetCode dataset from HuggingFace...")
        dataset = load_dataset("whiskwhite/leetcode-complete", split="train")
        print(f"Total problems in dataset: {len(dataset)}")
        
        # Filter for Easy + Free + Python3 code
        print("Filtering for: Easy + Free + Python3 Code...")
        
        def filter_conditions(example):
            if not (example['difficulty'] == 'Easy' and example['is_paid_only'] == False):
                return False
            
            code_snippets = example.get('code_snippets', [])
            for snippet in code_snippets:
                if isinstance(snippet, dict) and snippet.get('lang') == 'python3':
                    return True
            return False
        
        filtered_problems = dataset.filter(filter_conditions)
        print(f"Found {len(filtered_problems)} Easy FREE problems with Python3 code")
        
        if len(filtered_problems) == 0:
            print("No Easy FREE problems with Python3 code found!")
            return None
        
        # Get most recent
        problems_list = list(filtered_problems)
        problems_list.sort(key=lambda x: x['created_at_approx'], reverse=True)

        if len(problems_list) < 1:
            print("No Easy FREE problems found!")
            return None

        # Get the MOST recent problem (index 0)
        most_recent = problems_list[0]

        print(f"Selected MOST recent Easy problem: {most_recent['title']}")
        print(f"Created: {most_recent['created_at_approx']}")

        # Extract and clean Python3 code
        python3_code = extract_python3_code(most_recent.get('code_snippets', []))
        if python3_code:
            cleaned_code = clean_python_code(python3_code)
            most_recent_dict = dict(most_recent)
            most_recent_dict['python3_code'] = cleaned_code
            # Save to file
            filename = "most_recent_easy_free_problem.json"
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(most_recent_dict, f, indent=2, ensure_ascii=False, default=str)
            
            print(f"Saved problem data to: {filename}")
            return most_recent_dict
        else:
            print("No Python3 code found - skipping")
            return None
            
    except Exception as e:
        print(f"Error during scraping: {e}")
        return None



def main():
 

    print("LeetCode All-in-One Tool")
    print("Scrape → Generate Prompt → ChatGPT → Solutions → Complexity Analysis → Benchmark")
    print("="*60)

    # Step 1: Ask how many problems and difficulty
    try:
        num = int(input("How many problems do you want to scrape? ").strip())
        difficulty = input("Enter difficulty (Easy / Medium / Hard): ").strip().capitalize()
    except Exception:
        print("❌ Invalid input. Exiting.")
        return

    problems = load_latest_free_problems(difficulty, num)
    if not problems:
        print("❌ No problems found. Exiting.")
        return

    # Step 2: Ask once for models
    models_to_use = ask_user_choice()   # [], ["gpt-3.5-turbo"], ["gpt-4o"], or both

    all_solutions = {}  # {problem_title: {model: solution_file}}

    # Step 3: Generate prompts for all problems
    prompts_index = []
    for idx, problem_data in enumerate(problems, 1):
        print("\n" + "="*60)
        print(f"PROCESSING PROBLEM {idx}/{len(problems)}: {problem_data.get('title')}")
        print("="*60)

        display_problem_summary(problem_data)

        print("\nGenerating interview prompt...")
        prompt = generate_leetcode_prompt(problem_data)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        clean_title = problem_data.get('title', 'unknown').lower().replace(" ", "_").replace("-", "_")
        prompt_filename = os.path.join(
            OUTPUT_DIRS["prompts"],
            f"leetcode_prompt_{clean_title}_{timestamp}.txt"
        )
        with open(prompt_filename, "w", encoding="utf-8") as f:
            f.write(prompt)
        print(f"Prompt saved to: {prompt_filename}")

        prompts_index.append((problem_data, prompt, prompt_filename))

    # Step 4: Send to models + save solutions
    for problem_data, prompt, _ in prompts_index:
        problem_title = problem_data.get("title", "Unknown")
        solutions = {}

        if models_to_use:
            for model in models_to_use:
                solution_code = send_to_chatgpt(prompt, model)
                if solution_code:
                    solution_file = save_solution(solution_code, model, problem_title)
                    solutions[model] = solution_file

        all_solutions[problem_title] = solutions

        # Step 5: Complexity Analysis
        if solutions and ask_complexity_preference():
            solution_files = [s["filename"] for s in solutions.values() if isinstance(s, dict) and "filename" in s]
            calculate_cyclomatic_complexity(solution_files, problem_title)

        # Step 6: Submission
        if solutions and SUBMISSION_AVAILABLE:
            ask_leetcode_submission(solutions, problem_data)

        # Step 7: Benchmark
        if solutions and ask_benchmark_preference():
            results = {}
            for model, file in solutions.items():
                try:
                    exec_time = benchmark_solution(file, "solve", args=([],), runs=10)
                    results[model] = {"filename": file, "exec_time": exec_time}
                except Exception as e:
                    print(f"Benchmark failed for {model}: {e}")
            if results:
                save_benchmark_report(results, problem_title)

    # Step 8: Cleanup options
    print("\n============================================================")
    print("ALL STEPS COMPLETE! GENERATED FILES:")
    print("============================================================")
    for problem_title, solutions in all_solutions.items():
        print(f"Problem: {problem_title}")
        for model, file in solutions.items():
            print(f"  {model}: {file}")

    for problem_data, _, prompt_file in prompts_index:
        problem_title = problem_data.get("title", "Unknown")
        clean_title = problem_title.lower().replace(" ", "_").replace("-", "_")
        problem_file = os.path.join(
            OUTPUT_DIRS["problems"],
            f"{difficulty.lower()}_free_problem_{problems.index(problem_data)+1}.json"
        )
        solution_files = list(all_solutions.get(problem_title, {}).values())

    print("\n✅ Done!")




if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--difficulty", type=str, required=True,
                        help="Problem difficulty (Easy, Medium, Hard)")
    parser.add_argument("-n", "--num", type=int, required=True,
                        help="Number of problems to scrape")
    args = parser.parse_args()

    problems = load_latest_free_problems(args.difficulty, args.num)
    if problems:
        print(f"\nSUCCESS! Saved {len(problems)} {args.difficulty} FREE problems.")
    else:
        print("No matching problems found.")
