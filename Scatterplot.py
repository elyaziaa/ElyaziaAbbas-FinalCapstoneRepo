#!/usr/bin/env python3
"""
compare_correctness_scatter.py
----------------------------------------------------------
Visualizes correctness agreement between GPT-3.5-turbo and GPT-4o
for Easy, Medium, and Hard problems.

📈 Plot:
- X-axis: GPT-3.5 correctness (0 or 1)
- Y-axis: GPT-4o correctness (0 or 1)
- Each point = one problem (title_slug)
- Colors represent difficulty (Easy / Medium / Hard)

Paths:
    /Users/admin/Desktop/Elyazia/testing/initial_judge_results/easy/judge_results_easy.csv
    /Users/admin/Desktop/Elyazia/testing/initial_judge_results/medium/judge_results_medium.csv
    /Users/admin/Desktop/Elyazia/testing/initial_judge_results/hard/judge_results_hard.csv
----------------------------------------------------------
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# === Load the CSVs ===
paths = {
    "Easy": "/Users/admin/Desktop/Elyazia/testing/initial_judge_results/easy/judge_results_easy.csv",
    "Medium": "/Users/admin/Desktop/Elyazia/testing/initial_judge_results/medium/judge_results_medium.csv",
    "Hard": "/Users/admin/Desktop/Elyazia/testing/initial_judge_results/hard/judge_results_hard.csv",
}

dfs = []
for difficulty, path in paths.items():
    df = pd.read_csv(path)
    df["difficulty"] = difficulty
    dfs.append(df)

data = pd.concat(dfs, ignore_index=True)

# === Pivot: GPT-3.5 vs GPT-4o correctness per problem ===
pivot = (
    data.pivot_table(
        index=["title_slug", "difficulty"],
        columns="model",
        values="correct",
        aggfunc="first"
    )
    .reset_index()
)

# Rename columns safely
pivot.columns.name = None
pivot = pivot.rename(
    columns={"gpt-3.5-turbo": "GPT-3.5", "gpt-4o": "GPT-4o"}
)

# Remove rows with missing values (in case a model didn’t attempt it)
pivot = pivot.dropna(subset=["GPT-3.5", "GPT-4o"])

# Convert boolean to numeric
pivot["GPT-3.5"] = pivot["GPT-3.5"].astype(int)
pivot["GPT-4o"] = pivot["GPT-4o"].astype(int)

# === Plot ===
sns.set(style="whitegrid", font_scale=1.1)
plt.figure(figsize=(8, 6))

sns.scatterplot(
    data=pivot,
    x="GPT-3.5",
    y="GPT-4o",
    hue="difficulty",
    s=120,
    alpha=0.8,
    edgecolor="black"
)

# Add quadrant guides
plt.axhline(0.5, color="gray", linestyle="--", lw=1)
plt.axvline(0.5, color="gray", linestyle="--", lw=1)

plt.title("Per-Problem Correctness Comparison: GPT-3.5 vs GPT-4o")
plt.xlabel("GPT-3.5 Correctness (0 = Wrong, 1 = Correct)")
plt.ylabel("GPT-4o Correctness (0 = Wrong, 1 = Correct)")
plt.legend(title="Difficulty", loc="best")
plt.tight_layout()
plt.show()
