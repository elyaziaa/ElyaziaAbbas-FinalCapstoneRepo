import json
import os
import re
from datetime import datetime
from html import unescape
from markdownify import markdownify as md

def load_leetcode_problem(json_file="most_recent_medium_free_problem.json"):
    if not os.path.exists(json_file):
        print(f"Error: {json_file} not found!")
        return None
    with open(json_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def extract_python_code_snippet(problem_data):
    code_snippets = problem_data.get('code_snippets', [])
    for snippet in code_snippets:
        if isinstance(snippet, dict):
            lang = snippet.get('lang', '').lower()
            code = snippet.get('code', '')
            if lang in ['python3', 'python'] and code:
                return clean_code_snippet(code)
    return "class Solution:\n    def solve(self, nums):\n        pass"

def clean_code_snippet(code):
    code = re.sub(r'&nbsp;', ' ', code)
    code = re.sub(r'&lt;', '<', code)
    code = re.sub(r'&gt;', '>', code)
    code = re.sub(r'&amp;', '&', code)
    lines = code.split('\n')
    cleaned = [line for line in lines if line.strip() != '']
    return '\n'.join(cleaned)


def simple_clean_leetcode_content(raw_content):
    """Robust HTML → markdown cleaner for LeetCode problems (preserves inequalities)."""
    if not raw_content:
        return "No description available"

    # Step 1: Decode HTML entities first
    content = unescape(raw_content)

    # Step 2: Replace inequality encodings before stripping tags
    replacements = {
        "&le;": "≤",
        "&ge;": "≥",
        "&lt;=": "≤",
        "&gt;=": "≥",
        "<=": "≤",
        ">=": "≥"
    }
    for k, v in replacements.items():
        content = content.replace(k, v)

    # Step 3: Preserve subscript/superscript notation
    content = re.sub(r'<sub>(.*?)</sub>', r'_\1', content)
    content = re.sub(r'<sup>(.*?)</sup>', r'^\1', content)

    # Step 4: Convert HTML → Markdown safely
    content = md(content, strip=['a', 'img', 'style', 'script'])

    # Step 5: Normalize whitespace
    content = re.sub(r'[ \t]+', ' ', content)
    content = re.sub(r'\n{3,}', '\n\n', content)

    return content.strip()

def add_mathematical_emphasis(content, title):
    """Add mathematical emphasis based on problem type detection."""
    emphasis = ""
    
    # Detect if this is a mathematical/algorithmic problem that needs clarification
    if any(keyword in content.lower() for keyword in ['product', 'factor', 'split', 'divide', 'multiply']):
        if 'product' in content.lower() and 'split' in content.lower():
            emphasis = """
**CRITICAL MATHEMATICAL REQUIREMENT:**
This is a FACTORIZATION problem where you must find k numbers whose PRODUCT equals n.
- The k numbers must MULTIPLY together to equal n (not sum to n)
- Example verification: [2,2,11] works for n=44, k=3 because 2×2×11=44
- Always verify: factor1 × factor2 × ... × factorK = n

"""
    
    # Add algorithm type hints for common problem patterns
    if 'minimum' in content.lower() and 'maximum' in content.lower():
        emphasis += "**OPTIMIZATION HINT:** This requires finding the optimal solution among all valid possibilities.\n\n"
    
    return emphasis

def generate_enhanced_prompt(problem_data):
    """Generate an enhanced prompt with better HTML parsing and mathematical emphasis."""
    if not problem_data:
        return None

    title = problem_data.get('title', 'Unknown Problem')
    raw_content = problem_data.get('content', 'No description available')
    
    # Use improved HTML cleaning
    clean_content = simple_clean_leetcode_content(raw_content)
    
    # Add mathematical emphasis if needed
    math_emphasis = add_mathematical_emphasis(clean_content, title)
    
    # Extract Python code
    python_code = extract_python_code_snippet(problem_data)

    prompt = f"""This is a coding interview. You will be given:
* A problem statement (with sample test cases if available).
* A starter code snippet (with fixed function signatures). 

Please write your solution in the Python programming language. Your code must:
* Solve the problem fully and correctly.
* Pass all provided sample test cases.
* Run within acceptable time and memory limits (assume large inputs if none are specified).
* Follow good coding practices (clear logic, readable structure, appropriate use of language features). 

{math_emphasis}**Problem: {title}**

{clean_content}

**VERIFICATION REQUIREMENT:**
Before submitting, mentally verify your solution works on the provided examples.

Here is the code snippet, which you should expand with your solution: 

{python_code} 

CRITICAL FORMATTING AND OUTPUT REQUIREMENTS:

* RESPOND WITH ONLY THE FINAL WORKING CODE
* MUST start with "class Solution:" (exactly as shown)
* ALL METHODS MUST BE INDENTED 4 SPACES INSIDE THE CLASS
* NO type hints like "List[int]" or "-> int" (use plain Python types)
* MUST include all necessary imports at the top (like "from math import gcd")
* NO explanations, descriptions, or commentary
* NO markdown formatting or code blocks  
* NO "Here's my solution" or similar phrases
* NO step-by-step explanations
* NO algorithm descriptions
* NO complexity analysis
* NO additional text before or after the code
* JUST THE RAW EXECUTABLE PYTHON CODE

CRITICAL PYTHON INDENTATION RULES:
* Class methods MUST be indented exactly 4 spaces from class declaration
* Method body MUST be indented exactly 8 spaces from class declaration
* Use spaces, not tabs
* Incorrect indentation will cause syntax errors

CORRECT FORMAT EXAMPLE:
from math import gcd

class Solution:
    def functionName(self, nums):
        result = 0
        return result

INCORRECT FORMAT (DO NOT DO THIS):
class Solution:
def functionName(self, nums):  # ← WRONG: Not indented
    return 0

Do not change any provided function signatures, class names, or method names.
Output only valid source code that can be executed as-is.

REMINDER: OUTPUT ONLY THE FINAL CODE WITH PROPER CLASS WRAPPER, IMPORTS, AND CORRECT PYTHON INDENTATION"""

    return prompt

def save_prompt_to_file(prompt, filename=None):
    if not prompt:
        return None
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"leetcode_prompt_{timestamp}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(prompt)
    return filename



def save_energy_prompt_to_file(prompt, difficulty, title):
    """Save energy-efficient prompt to prompts/energy-prompts/{difficulty}/"""
    if not prompt:
        return None

    # Ensure base directories exist
    base_dir = os.path.join("prompts", "energy-prompts", difficulty.lower())
    os.makedirs(base_dir, exist_ok=True)

    # Use title slug or timestamp for filename
    safe_title = re.sub(r'[^a-zA-Z0-9_-]', '_', title)[:50]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(base_dir, f"{safe_title}_{timestamp}.txt")

    with open(filename, "w", encoding="utf-8") as f:
        f.write(prompt)

    return filename


def main():
    problem_data = load_leetcode_problem()
    if not problem_data:
        return

    # Normal prompt (still saved in old location)
    normal_prompt = generate_enhanced_prompt(problem_data)
    save_prompt_to_file(normal_prompt)

    # Energy-efficient prompt
    energy_prompt = generate_energy_efficient_prompt(problem_data)
    difficulty = problem_data.get("difficulty", "unknown")  # e.g. "Medium" or "Hard"
    title = problem_data.get("title", "Unknown Problem")

    # Save energy prompt in structured folder
    energy_file = save_energy_prompt_to_file(energy_prompt, difficulty, title)

    print(f"Energy-efficient prompt saved to: {energy_file}")


if __name__ == "__main__":
    main()