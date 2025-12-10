
import json
import timeit
import os
import re
import signal
import sys
import atexit
import tempfile
import shutil
import subprocess
import tempfile
import importlib.util
from timeit import Timer
from datetime import datetime
from dotenv import load_dotenv
from html import unescape
from markdownify import markdownify as md
import openai
import csv
import argparse
from scrape import load_latest_free_problems

JUDGE_CSV_FILE = "judge_results.csv"

# def load_solved_slugs():
#     solved_slugs, solved_ids = set(), set()
#     if os.path.exists(JUDGE_CSV_FILE):
#         with open(JUDGE_CSV_FILE, newline="", encoding="utf-8") as f:
#             reader = csv.DictReader(f)
#             for row in reader:
#                 slug = row.get("title_slug") or row.get("Title Slug")
#                 qid = row.get("question_id")
#                 if slug:
#                     solprompt_filenameved_slugs.add(slug.strip())
#                 if qid and qid != "Unknown":
#                     solved_ids.add(str(qid).strip())
#     return solved_slugs, solved_ids

OUTPUT_DIRS = {
    "problems": "scraped_problems",
    "prompts": "prompts",
    "solutions": "solutions",
    "complexity": "complexity_reports",
    "benchmarks": "benchmarks"
}
def get_output_dir(base, difficulty):
    folder = os.path.join(base, difficulty.lower())
    os.makedirs(folder, exist_ok=True)
    return folder


# Ensure directories exist
for d in OUTPUT_DIRS.values():
    os.makedirs(d, exist_ok=True)
try:
    from cyclomatic.calculator.base import Block
    from cyclomatic.ast.to_ast import to_ast
    from cyclomatic.calculator import calculate
    CYCLOMATIC_AVAILABLE = True
    print("Using cyclomatic library for complexity analysis")
except ImportError:
    try:
        from pyccmetrics import Metrics
        CYCLOMATIC_AVAILABLE = True
        COMPLEXITY_LIBRARY = "pyccmetrics"
        print("Using pyccmetrics library for complexity analysis")
    except ImportError:
        CYCLOMATIC_AVAILABLE = False
        print("Warning: No complexity analysis library available.")
        print("Install with: pip install cyclomatic OR pip install pyccmetrics")

# Load environment variables
load_dotenv()

# Import the submission module
try:
    from leetcode_submission import ask_leetcode_submission, submit_to_leetcode, save_judge_result_csv
    SUBMISSION_AVAILABLE = True
except ImportError:
    print("Warning: leetcode_submission.py not found. Submission features disabled.")
    SUBMISSION_AVAILABLE = False



# Import complexity analysis module
try:
    from pyccmetrics import Metrics
    COMPLEXITY_AVAILABLE = True
except ImportError:
    print("Warning: pyccmetrics not installed. Complexity analysis disabled.")
    print("Install with: pip install pyccmetrics")
    COMPLEXITY_AVAILABLE = False

# Global list to track temporary files for cleanup
TEMP_FILES = []


def retry_submission(solution_file, problem_title, model, difficulty, slug=None, qid=None, max_retries=5):
    for attempt in range(1, max_retries + 1):
        print(f"📤 Resubmitting {solution_file} for {problem_title} ({model}) (attempt {attempt}/{max_retries}) ...")
        try:
            # pass slug and qid directly if available
            result = submit_to_leetcode(
                solution_file,
                slug or problem_title,  # slug preferred, fallback to title
                qid=qid
            )

            if result:
                save_judge_result_csv(
                    {
                        "title": problem_title,
                        "title_slug": slug,
                        "id": qid,
                        "difficulty": difficulty,
                    },
                    model,
                    solution_file,
                    result
                )
                print(f"✅ Resubmission successful for {problem_title} ({model})")
                return
        except Exception as e:
            print(f"❌ Attempt {attempt} failed: {e}")

        if attempt < max_retries:
            print("🔄 Retrying...")

    print(f"🚨 Max retries reached. Skipping {solution_file}")


def ask_benchmark_preference():
    """Ask the user if they want to measure execution time."""
    print("\n" + "="*50)
    print("EXECUTION TIME OPTION")
    print("="*50)
    print("Would you like to benchmark the solution execution time?")
    print("1. Yes")
    print("2. No")
    
    while True:
        choice = input("\nEnter your choice (1-2): ").strip()
        if choice == "1":
            return True
        elif choice == "2":
            return False
        else:
            print("Invalid choice. Please enter 1 or 2.")
def benchmark_solution(filename, function_name, args=(), runs=10):
    spec = importlib.util.spec_from_file_location("solution_module", filename)
    solution_module = importlib.util.module_from_spec(spec)
    sys.modules["solution_module"] = solution_module
    spec.loader.exec_module(solution_module)
    func = getattr(solution_module, function_name)
    
    timer = lambda: func(*args)
    exec_time = timeit.timeit(timer, number=runs) / runs
    print(f"Average execution time over {runs} runs: {exec_time:.6f} seconds")
    return exec_time

def simple_clean_leetcode_content(raw_content):
    if not raw_content:
        return "No description available"
    content = unescape(raw_content)
    replacements = {"&le;": "≤", "&ge;": "≥", "&lt;=": "≤", "&gt;=": "≥"}
    for k, v in replacements.items():
        content = content.replace(k, v)
    content = re.sub(r'<sub>(.*?)</sub>', r'_\1', content)
    content = re.sub(r'<sup>(.*?)</sup>', r'^\1', content)
    content = md(content, strip=['a', 'img', 'style', 'script'])
    content = re.sub(r'[ \t]+', ' ', content)
    content = re.sub(r'\n{3,}', '\n\n', content)
    return content.strip()



def register_temp_file(filepath):
    """Register a file for cleanup on exit."""
    if filepath and filepath not in TEMP_FILES:
        TEMP_FILES.append(filepath)


def extract_model_from_filename(filename):
    """Extract model name from solution filename."""
    basename = os.path.basename(filename)
    if basename.startswith('gpt35turbo_'):
        return 'gpt-3.5-turbo'
    elif basename.startswith('gpt4o_'):
        return 'gpt-4o'
    else:
        # Try to extract from filename pattern
        parts = basename.split('_')
        if len(parts) > 0:
            return parts[0]
        return 'unknown'






def extract_python3_code(code_snippets):
    if not code_snippets:
        return None
    for snippet in code_snippets:
        if isinstance(snippet, dict) and snippet.get("lang") == "python3":
            return snippet.get("code", "")
    for snippet in code_snippets:
        if isinstance(snippet, dict) and snippet.get("lang") == "python":
            return snippet.get("code", "")
    return None


def clean_python_code(code):
    if not code:
        return None
    cleaned = re.sub(r':\s*List\[[^\]]+\]', '', code)
    cleaned = re.sub(r'\s*->\s*[^:]+:', ':', cleaned)
    cleaned = re.sub(r'""".*?"""', '', cleaned, flags=re.DOTALL)
    lines = [line.rstrip() for line in code.split("\n")]
    return "\n".join([l for l in lines if l.strip()]).strip()




def generate_leetcode_prompt(problem_data):
    title = problem_data.get('title', 'Unknown Problem')
    raw_content = problem_data.get('content', 'No description available')
    clean_content = simple_clean_leetcode_content(raw_content)
    python_code = problem_data.get('python3_code', "class Solution:\n    def solve(self, nums):\n        pass")

    control_block = """Output requirements:
- Respond ONLY with Python code.
- Start with "class Solution:" exactly.
- Expand the provided method body only.
- Do NOT use type hints (no List[int], no -> int).
- No markdown formatting, no commentary, no explanations.
- Use 4 spaces for each indentation level.
"""

    return f"Problem: {title}\n\n{clean_content}\n\nHere is the code snippet:\n\n{python_code}\n\n{control_block}"


def send_to_chatgpt(prompt, model="gpt-3.5-turbo"):
    try:
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("Error: OPENAI_API_KEY not set.")
            return None
        openai.api_key = api_key
        print(f"Sending prompt to {model}...")
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        code = response.choices[0].message.content.strip()
        if code.startswith("```"):
            lines = code.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines[-1].startswith("```"):
                lines = lines[:-1]
            code = "\n".join(lines)
        print(f"Successfully received solution from {model}")
        return code
    except Exception as e:
        print(f"Error sending to {model}: {e}")
        return None

def save_execution_time(sec, method_name, problem_title, model, repeats):
    """Save execution benchmark results to a JSON file."""
    try:
        clean_title = problem_title.lower().replace(' ', '_').replace('-', '_')
        clean_title = ''.join(c for c in clean_title if c.isalnum() or c == '_')

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_filename = f"benchmark_report_{clean_title}_{timestamp}.json"

        report = {
            'problem_title': problem_title,
            'method': method_name,
            'model': model,
            'average_execution_time_sec': sec,
            'repeats': repeats,
            'analysis_timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        with open(report_filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)

        register_temp_file(report_filename)
        print(f"Saved benchmark report to: {report_filename}")
        return report_filename
    except Exception as e:
        print(f"Error saving benchmark report: {e}")
        return None


def save_solution(solution_code, model, problem_title, difficulty):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    clean_title = problem_title.lower().replace(" ", "_").replace("-", "_")
    model_prefix = model.replace(".", "").replace("-", "")

    # ✅ Difficulty folder first
    base_dir = get_output_dir(OUTPUT_DIRS["solutions"], difficulty)

    # Problem + model subfolders
    problem_dir = os.path.join(base_dir, clean_title, model_prefix)
    os.makedirs(problem_dir, exist_ok=True)

    filename = os.path.join(problem_dir, f"{model_prefix}_{clean_title}_{timestamp}.py")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(solution_code)
    print(f"Saved solution to: {filename}")
    return filename





def display_problem_summary(problem_data):
    print("\n" + "="*60)
    print("PROBLEM SUMMARY")
    print("="*60)
    print(f"Title: {problem_data.get('title', 'Unknown')}")
    print(f"ID: {problem_data.get('id', 'Unknown')}")
    print(f"Difficulty: {problem_data.get('difficulty', 'Unknown')}")
    print(f"URL: {problem_data.get('url', 'Unknown')}")
    total_accepted = problem_data.get('total_accepted', 0)
    total_submissions = problem_data.get('total_submissions', 0)
    if total_submissions > 0:
        acceptance_rate = (total_accepted / total_submissions) * 100
        print(f"Acceptance Rate: {acceptance_rate:.2f}%")
    print("="*60)

def ask_user_choice():
    print("\nWhich models would you like to use?")
    print("1. GPT-3.5 Turbo only")
    print("2. GPT-4o only")
    print("3. Both GPT-3.5 and GPT-4o")
    print("4. Skip (just scrape and generate prompt)")
    while True:
        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1": return ["gpt-3.5-turbo"]
        if choice == "2": return ["gpt-4o"]
        if choice == "3": return ["gpt-3.5-turbo", "gpt-4o"]
        if choice == "4": return []
        print("Invalid choice.")



def ask_complexity_preference():
    """Ask user if they want to perform complexity analysis."""
    print("\n" + "="*50)
    print("COMPLEXITY ANALYSIS OPTION")
    print("="*50)
    print("Would you like to analyze the cyclomatic complexity of the generated solutions?")
    print("This will calculate code complexity metrics to help compare solution quality.")
    print()
    print("1. Yes - Analyze complexity")
    print("2. No - Skip complexity analysis")
    
    while True:
        choice = input("\nEnter your choice (1-2): ").strip()
        
        if choice == "1":
            return True
        elif choice == "2":
            return False
        else:
            print("Invalid choice. Please enter 1 or 2.")

def calculate_manual_complexity(filename):
    """Manual cyclomatic complexity calculation as final fallback."""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Count lines of code (excluding comments and blank lines)
        lines = content.split('\n')
        code_lines = 0
        for line in lines:
            stripped = line.strip()
            if stripped and not stripped.startswith('#'):
                code_lines += 1
        
        # Count complexity factors
        complexity = 1  # Base complexity
        
        # Count decision points
        complexity += content.count('if ')
        complexity += content.count('elif ')
        complexity += content.count('while ')
        complexity += content.count('for ')
        complexity += content.count('except ')
        complexity += content.count(' and ')
        complexity += content.count(' or ')
        complexity += content.count('?')  # Ternary operators
        
        # Count function definitions
        import re
        functions = re.findall(r'def\s+\w+', content)
        
        return {
            'filename': filename,
            'cyclomatic_complexity': {
                'average': complexity / max(len(functions), 1),
                'maximum': complexity,
                'total': complexity
            },
            'lines_of_code': code_lines,
            'full_metrics': {
                'manual_calculation': True,
                'functions_found': len(functions),
                'decision_points': complexity - 1
            }
        }
        
    except Exception as e:
        print(f"Manual complexity calculation failed: {e}")
        return None

def calculate_cyclomatic_complexity(solution_files, problem_title, difficulty):
    """Calculate cyclomatic complexity for all solution files."""
    if not CYCLOMATIC_AVAILABLE:
        print("\nSkipping complexity analysis - no complexity library available")
        print("Install with: pip install cyclomatic")
        return {}
    
    if not solution_files:
        print("\nNo solution files to analyze")
        return {}
    
    print("\n" + "="*60)
    print("STEP 3: CYCLOMATIC COMPLEXITY ANALYSIS")
    print("="*60)
    
    complexity_results = {}
    
    for filename in solution_files:
        if not os.path.exists(filename):
            print(f"Warning: File {filename} not found, skipping complexity analysis")
            continue
        
        print(f"\nAnalyzing complexity for: {filename}")
        
        # Try pyccmetrics if available
        if 'COMPLEXITY_LIBRARY' in globals() and COMPLEXITY_LIBRARY == "pyccmetrics":
            try:
                print("  Trying pyccmetrics...")
                success = False
                
                # Try with file path directly
                try:
                    metrics = Metrics(filename)
                    metrics.calculate()
                    success = True
                    print("  Using pyccmetrics with file path")
                except Exception:
                    # Try with directory approach
                    try:
                        temp_dir = tempfile.mkdtemp()
                        temp_file = os.path.join(temp_dir, "solution.py")
                        shutil.copy2(filename, temp_file)
                        
                        metrics = Metrics(temp_dir)
                        metrics.calculate()
                        success = True
                        print("  Using pyccmetrics with directory")
                        
                        # Clean up temp directory
                        shutil.rmtree(temp_dir)
                        
                    except Exception:
                        # Clean up temp dir if it exists
                        try:
                            if 'temp_dir' in locals() and os.path.exists(temp_dir):
                                shutil.rmtree(temp_dir)
                        except:
                            pass
                
                if success:
                    # Extract metrics
                    metrics_dict = metrics.metrics_dict
                    method_metrics = metrics_dict.get('methods', {})
                    vg_complexity = method_metrics.get('VG', {})
                    
                    file_metrics = metrics_dict.get('files', {})
                    tloc = file_metrics.get('TLOC', {})
                    if isinstance(tloc, dict):
                        tloc = tloc.get('value', 0)
                    
                    complexity_data = {
                        'average': vg_complexity.get('avg', 0),
                        'maximum': vg_complexity.get('max', 0),
                        'total': vg_complexity.get('total', 0)
                    }
                    
                    model_name = extract_model_from_filename(filename)
                    complexity_results[model_name] = {
                        'filename': filename,
                        'cyclomatic_complexity': complexity_data,
                        'lines_of_code': tloc,
                        'full_metrics': metrics_dict
                    }
                    
                    print(f"  Model: {model_name}")
                    print(f"  Total Lines of Code: {tloc}")
                    print(f"  Cyclomatic Complexity:")
                    print(f"    Average: {complexity_data['average']:.2f}")
                    print(f"    Maximum: {complexity_data['maximum']}")
                    print(f"    Total: {complexity_data['total']}")
                    continue
                    
            except Exception as e:
                print(f"  pyccmetrics failed: {e}")
        
        # Fallback to manual calculation
        print("  Falling back to manual complexity analysis...")
        manual_result = calculate_manual_complexity(filename)
        if manual_result:
            model_name = extract_model_from_filename(filename)
            complexity_results[model_name] = manual_result
            
            print(f"  Model: {model_name}")
            print(f"  Total Lines of Code: {manual_result['lines_of_code']}")
            print(f"  Cyclomatic Complexity (Manual):")
            print(f"    Average: {manual_result['cyclomatic_complexity']['average']:.2f}")
            print(f"    Maximum: {manual_result['cyclomatic_complexity']['maximum']}")
            print(f"    Total: {manual_result['cyclomatic_complexity']['total']}")
        else:
            print(f"  All complexity analysis methods failed for {filename}")
    
    # Save complexity report
    if complexity_results:
        save_complexity_report(complexity_results, problem_title, difficulty)
        print(f"\nComplexity analysis complete! Analyzed {len(complexity_results)} solution(s).")
    else:
        print("\nNo complexity analysis results to save.")
    
    return complexity_results

def save_complexity_report(complexity_results, problem_title, difficulty):
    """Save complexity analysis report to file."""
    try:
        clean_title = problem_title.lower().replace(' ', '_').replace('-', '_')
        clean_title = ''.join(c for c in clean_title if c.isalnum() or c == '_')

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_dir = get_output_dir(OUTPUT_DIRS["complexity"], difficulty)
        report_filename = os.path.join(
            report_dir,
            f"complexity_report_{clean_title}_{timestamp}.json"
        )
        with open(report_filename, "w", encoding="utf-8") as f:
            json.dump(complexity_results, f, indent=2)
        print(f"📊 Complexity report saved to {report_filename}")
    except Exception as e:
        print(f"Error saving complexity report: {e}")

def display_complexity_summary(complexity_results):
    """Display a summary of complexity analysis results."""
    if len(complexity_results) <= 1:
        return
    
    print(f"\n" + "="*50)
    print("COMPLEXITY COMPARISON SUMMARY")
    print("="*50)
    
    # Sort by total complexity
    sorted_results = sorted(
        complexity_results.items(),
        key=lambda x: x[1]['cyclomatic_complexity']['total']
    )
    
    print("Ranking by Total Cyclomatic Complexity (Lower is Better):")
    for i, (model, data) in enumerate(sorted_results, 1):
        total_complexity = data['cyclomatic_complexity']['total']
        avg_complexity = data['cyclomatic_complexity']['average']
        lines_of_code = data['lines_of_code']
        
        print(f"{i}. {model}")
        print(f"   Total Complexity: {total_complexity}")
        print(f"   Average Complexity: {avg_complexity:.2f}")
        print(f"   Lines of Code: {lines_of_code}")
        print()
    
    if len(sorted_results) >= 2:
        best_model, best_data = sorted_results[0]
        worst_model, worst_data = sorted_results[-1]
        
        print(f"🏆 Least Complex Solution: {best_model}")
        print(f"   (Total Complexity: {best_data['cyclomatic_complexity']['total']})")
        print(f"⚠️  Most Complex Solution: {worst_model}")
        print(f"   (Total Complexity: {worst_data['cyclomatic_complexity']['total']})")
def save_benchmark_report(results, problem_title, difficulty):
    """Save benchmark results to a JSON file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = problem_title.lower().replace(" ", "_").replace("-", "_")
    bench_dir = get_output_dir(OUTPUT_DIRS["benchmarks"], difficulty)
    filename = os.path.join(bench_dir, f"benchmark_report_{safe_title}_{timestamp}.json")
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)
        print(f"⚡ Benchmark report saved to {filename}")
    except Exception as e:
        print(f"Error saving benchmark report: {e}")


def main():
    parser = argparse.ArgumentParser(description="LeetCode All-in-One Tool")

    parser.add_argument("--difficulty", type=str,
                        help="Problem difficulty (Easy, Medium, Hard)")
    parser.add_argument("--num", type=int,
                        help="Number of problems to scrape")
    parser.add_argument("--models", nargs="+", default=["gpt-4o"],
                        help="Models to use: gpt-3.5-turbo, gpt-4o, or both")
    parser.add_argument("--complexity", choices=["yes", "no"], default="no",
                        help="Perform cyclomatic complexity analysis")
    parser.add_argument("--benchmark", choices=["yes", "no"], default="no",
                        help="Perform execution benchmarking")
    parser.add_argument("--submit", choices=["auto", "skip"], default="auto",
                        help="Submit solutions to LeetCode automatically (no prompts)")
    parser.add_argument("--resubmit", type=str,
                        help="Resubmit a specific solution file (.py) or all failed ones from a CSV log")

    args = parser.parse_args()

    # 🔄 Handle resubmission mode
    if args.resubmit:
        if args.resubmit.endswith(".py"):
            retry_submission(args.resubmit, "custom_problem", "manual", "custom")
        elif args.resubmit.endswith(".csv"):
            with open(args.resubmit, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row["correct"] != "True":  # resubmit only non-accepted ones
                        solution_file = row["solution_file"]
                        model = row["model"]
                        problem_title = row["title"]
                        print(f"🔄 Resubmitting {problem_title} ({model}) → {solution_file}")
                        slug = row.get("title_slug")
                        qid = row.get("question_id")

                        retry_submission(
                            solution_file,
                            problem_title,
                            model,
                            row["difficulty"],
                            slug=slug,
                            qid=qid
                        )

        sys.exit(0)

    # Handle model selection
    if len(args.models) == 1 and args.models[0].lower() == "both":
        models_to_use = ["gpt-4o", "gpt-3.5-turbo"]
    else:
        models_to_use = args.models

    print("LeetCode All-in-One Tool")
    print("Scrape → Generate Prompt → ChatGPT → Solutions → Complexity Analysis → Benchmark")
    print("="*60)

    difficulty = args.difficulty.capitalize()
    num = args.num

    problems = load_latest_free_problems(difficulty, num)
    if not problems:
        print("❌ No problems found. Exiting.")
        return

    all_solutions = {}
    prompts_index = []

    # Generate prompts for all problems
    for idx, problem_data in enumerate(problems, 1):
        print("\n" + "="*60)
        print(f"PROCESSING PROBLEM {idx}/{len(problems)}: {problem_data.get('title')}")
        print("="*60)

        display_problem_summary(problem_data)
        prompt = generate_leetcode_prompt(problem_data)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        clean_title = problem_data.get('title', 'unknown').lower().replace(" ", "_").replace("-", "_")
        prompt_dir = get_output_dir(OUTPUT_DIRS["prompts"], difficulty)
        prompt_filename = os.path.join(prompt_dir, f"leetcode_prompt_{clean_title}_{timestamp}.txt")
        with open(prompt_filename, "w", encoding="utf-8") as f:
            f.write(prompt)
        print(f"Prompt saved to: {prompt_filename}")

        prompts_index.append((problem_data, prompt, prompt_filename))

    # Generate solutions
    for problem_data, prompt, _ in prompts_index:
        problem_title = problem_data.get("title", "Unknown")
        solutions = {}

        for model in models_to_use:
            solution_code = send_to_chatgpt(prompt, model)
            if solution_code:
                solution_file = save_solution(solution_code, model, problem_title, difficulty)
                solutions[model] = {
                    "filename": solution_file,
                    "model": model,
                    "problem": problem_title
                }

        all_solutions[problem_title] = solutions

        # Complexity analysis
        if solutions and args.complexity == "yes":
            solution_files = [s["filename"] for s in solutions.values()]
            calculate_cyclomatic_complexity(solution_files, problem_title, difficulty)

        # Submissions
        if solutions and args.submit == "auto" and SUBMISSION_AVAILABLE:
            for model, info in solutions.items():
                print(f"\n📤 Auto-submitting {info['filename']} for {problem_title} ...")
                max_retries = 5
                attempt = 0
                while attempt < max_retries:
                    print(f"\n📤 Auto-submitting {info['filename']} for {problem_title} (attempt {attempt+1}/{max_retries}) ...")
                    result = submit_to_leetcode(info["filename"], problem_data["url"])
                    if result:
                        save_judge_result_csv(problem_data, model, info["filename"], result)
                        break
                    else:
                        print("❌ Submission failed.")
                        attempt += 1
                        if attempt < max_retries:
                            print("🔄 Retrying...")
                        else:
                            print("🚨 Max retries reached. Skipping this submission.")

        # Benchmark
        if solutions and args.benchmark == "yes":
            results = {}
            for model, info in solutions.items():
                try:
                    exec_time = benchmark_solution(info["filename"], "solve", args=([],), runs=10)
                    results[model] = {"filename": info["filename"], "exec_time": exec_time}
                except Exception as e:
                    print(f"Benchmark failed for {model}: {e}")
            if results:
                save_benchmark_report(results, problem_title, difficulty)

    # Cleanup
    print("\n============================================================")
    print("ALL STEPS COMPLETE! GENERATED FILES:")
    print("============================================================")
    for problem_title, solutions in all_solutions.items():
        print(f"Problem: {problem_title}")
        for model, info in solutions.items():
            print(f"  {model}: {info['filename']}")

    print("\n✅ Done!")


if __name__ == "__main__":
    main()
