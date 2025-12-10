#!/usr/bin/env python3
"""
cyclomatic_complexity_total_only.py
----------------------------------------------------------
Measures **total cyclomatic complexity** for all .py files under:

  1. /Users/admin/Desktop/Elyazia/testing/EE2/Correct_Solutions/
  2. /Users/admin/Desktop/Elyazia/testing/EE2/LLM-solutions/energy-efficient/

Scans both 'easy' and 'medium' subfolders in each and
saves the resulting CSVs to:

  /Users/admin/Desktop/Elyazia/testing/METRICS/Cyclomatic_Results/

Each CSV has one row per file with total complexity and rank:
  • correct_solutions_easy_complexity.csv
  • correct_solutions_medium_complexity.csv
  • energy_efficient_easy_complexity.csv
  • energy_efficient_medium_complexity.csv
----------------------------------------------------------
"""

import os
import csv
from pathlib import Path
from radon.complexity import cc_visit, cc_rank

# ====== CONFIGURATION ======
BASE_DIRS = {
    "correct_solutions": Path("/Users/admin/Desktop/Elyazia/testing/EE2/Correct_Solutions/"),
    "energy_efficient": Path("/Users/admin/Desktop/Elyazia/testing/EE2/LLM-solutions/energy-efficient/")
}
DIFFICULTIES = ["easy", "medium"]

# Output folder under METRICS
OUTPUT_DIR = Path("/Users/admin/Desktop/Elyazia/testing/METRICS/Cyclomatic_Results/")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ====== COLLECT FILES ======
def get_py_files(base_dir, diff):
    diff_path = base_dir / diff
    if not diff_path.exists():
        return []
    return [Path(root) / f for root, _, files in os.walk(diff_path) for f in files if f.endswith(".py")]

# ====== ANALYZE SINGLE FILE ======
def analyze_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            code = f.read()
        blocks = cc_visit(code)

        complexities = [block.complexity for block in blocks]
        total = sum(complexities) if complexities else 0
        rank = cc_rank(total) if total > 0 else "N/A"

        return [{
            "file": str(file_path),
            "complexity": total,
            "rank": rank
        }]
    except Exception as e:
        print(f"❌ Error analyzing {file_path}: {e}")
        return []

# ====== ANALYZE EACH DIFFICULTY ======
def analyze_folder(base_dir: Path, label: str, difficulty: str):
    print(f"\n📂 Analyzing {label.upper()} - {difficulty.upper()}...")

    py_files = get_py_files(base_dir, difficulty)
    print(f"Found {len(py_files)} Python files.\n")

    all_results = []
    for file_path in py_files:
        print(f"🔍 {file_path}")
        all_results.extend(analyze_file(file_path))

    # ====== SAVE RESULTS ======
    output_csv = OUTPUT_DIR / f"{label}_{difficulty}_complexity.csv"
    with open(output_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["file", "complexity", "rank"])
        writer.writeheader()
        writer.writerows(all_results)

    print(f"\n💾 Saved: {output_csv}\n")

# ====== MAIN ======
def main():
    for label, base_dir in BASE_DIRS.items():
        for difficulty in DIFFICULTIES:
            analyze_folder(base_dir, label, difficulty)

if __name__ == "__main__":
    main()
