"""
results_summary_table.py
Generates a clean summary table comparing GPT-3.5 and GPT-4o results
across Easy and Medium datasets.
"""

import pandas as pd

# ======================================================
# 1️⃣ ENTER YOUR REAL RESULTS
# ======================================================

data = [
    {
        "Difficulty": "Easy",
        "GPT-3.5 Solved": 6,
        "GPT-4o Solved": 8,
        "Both Solved": 6,
        "GPT-3.5 Unique": 0,
        "GPT-4o Unique": 2,
        "Total Problems": 10
    },
    {
        "Difficulty": "Medium",
        "GPT-3.5 Solved": 4,
        "GPT-4o Solved": 8,
        "Both Solved": 2,
        "GPT-3.5 Unique": 2,
        "GPT-4o Unique": 6,
        "Total Problems": 40
    }
]

# ======================================================
# 2️⃣ CONVERT TO TABLE
# ======================================================

df = pd.DataFrame(data)

# Print as a nice formatted table
print("\n=== GPT-3.5 vs GPT-4o Results Summary ===\n")
print(df.to_string(index=False))

# ======================================================
# 3️⃣ SAVE TO CSV (optional)
# ======================================================

df.to_csv("results_summary.csv", index=False)
print("\nTable saved as results_summary.csv ✅")
