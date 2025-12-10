#!/usr/bin/env python3
"""
timeit_dual_benchmark.py
----------------------------------------------------------
Runs timeit benchmarks on all .py solution files inside:
  1. /Users/admin/Desktop/Elyazia/testing/METRICS/Initial/Solutions+SampleRun/
  2. /Users/admin/Desktop/Elyazia/testing/METRICS/Energy/Solutions+SampleRun/

Each file is executed 10 times with timeit.
Average runtime (in seconds) is saved in two separate CSVs:
  • initial_timeit_results.csv
  • energy_timeit_results.csv
----------------------------------------------------------
⚠️  All files must be self-contained and runnable (no input required).
----------------------------------------------------------
"""

import os
import csv
import timeit
from pathlib import Path

# ====== CONFIGURATION ======
BASE_DIRS = {
    "initial": Path("/Users/admin/Desktop/Elyazia/testing/METRICS/Initial /Solutions+SampleRun/"),
    "energy": Path("/Users/admin/Desktop/Elyazia/testing/METRICS/Energy/Solutions+SampleRun/")
}
DIFFICULTIES = ["easy copy", "medium copy"]
RUNS = 10


# ====== COLLECT FILES ======
def get_solution_files(base_dir):
    files = []
    for diff in DIFFICULTIES:
        diff_path = base_dir / diff
        if not diff_path.exists():
            continue
        for root, _, filenames in os.walk(diff_path):
            for file in filenames:
                if file.endswith(".py"):
                    files.append({
                        "difficulty": diff.replace(" copy", ""),
                        "file_path": Path(root) / file
                    })
    return files


# ====== EXTRACT INFO ======
def extract_info(file_path: Path):
    parts = file_path.parts
    model = parts[-2] if len(parts) >= 2 else "unknown"
    slug = file_path.stem
    return model, slug


# ====== TIME THE EXECUTION ======
def measure_time(file_path: Path, runs=RUNS):
    stmt = f"exec(open(r'''{file_path}''').read(), {{}})"
    times = timeit.repeat(stmt, repeat=runs, number=1)
    return sum(times) / len(times)


# ====== RUN BENCHMARKS FOR ONE BASE FOLDER ======
def benchmark_folder(base_dir: Path, label: str):
    results = []
    files = get_solution_files(base_dir)

    print(f"\n📂 Benchmarking {label.upper()} folder ({len(files)} files found):\n")

    for entry in files:
        file_path = entry["file_path"]
        difficulty = entry["difficulty"]
        model, slug = extract_info(file_path)

        print(f"⏱️ Running {slug} ({model}, {difficulty})...")
        try:
            avg_time = measure_time(file_path)
            results.append([slug, model, difficulty, str(file_path), avg_time])
            print(f"✅ {slug}: {avg_time:.6f} seconds (avg of {RUNS})")
        except Exception as e:
            print(f"❌ Error in {slug}: {e}")
            results.append([slug, model, difficulty, str(file_path), "ERROR"])

    output_csv = base_dir / f"{label}_timeit_results.csv"
    output_csv.parent.mkdir(parents=True, exist_ok=True)  # ✅ ensure directory exists

    with open(output_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["problem_slug", "model", "difficulty", "file_path", "avg_time_seconds"])
        writer.writerows(results)

    print(f"\n💾 Results for {label.upper()} saved to: {output_csv}")


# ====== MAIN ======
def main():
    for label, base_dir in BASE_DIRS.items():
        benchmark_folder(base_dir, label)


if __name__ == "__main__":
    main()
