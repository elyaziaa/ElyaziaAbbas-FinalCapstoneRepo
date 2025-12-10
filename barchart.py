#!/usr/bin/env python3
"""
accuracy_by_difficulty.py
----------------------------------------------------------
Visualizes how GPT-3.5-turbo and GPT-4o perform across
Easy, Medium, and Hard problem sets.

📊 Chart:
Grouped bar plot showing mean accuracy per model per difficulty.

Paths:
    /Users/admin/Desktop/Elyazia/testing/initial_judge_results/easy/judge_results_easy.csv
    /Users/admin/Desktop/Elyazia/testing/initial_judge_results/medium/judge_results_medium.csv
    /Users/admin/Desktop/Elyazia/testing/initial_judge_results/hard/judge_results_hard.csv
----------------------------------------------------------
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# === Load datasets ===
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

# === Aggregate accuracy ===
accuracy = (
    data.groupby(["difficulty", "model"])["correct"]
    .mean()
    .reset_index()
)

# Optional: sort difficulty order
difficulty_order = ["Easy", "Medium", "Hard"]
accuracy["difficulty"] = pd.Categorical(accuracy["difficulty"], categories=difficulty_order, ordered=True)
accuracy = accuracy.sort_values("difficulty")

# === Plot ===
sns.set(style="whitegrid", font_scale=1.2)
plt.figure(figsize=(8, 6))

sns.barplot(
    data=accuracy,
    x="difficulty",
    y="correct",
    hue="model",
    palette="Set2",
    edgecolor="black"
)

# Add labels on top of bars
for container in plt.gca().containers:
    plt.bar_label(container, fmt="%.2f", label_type="edge", fontsize=10)

plt.title("Model Accuracy by Difficulty", pad=15)
plt.xlabel("Problem Difficulty")
plt.ylabel("Accuracy (Proportion Correct)")
plt.ylim(0, 1)
plt.legend(title="Model")
plt.tight_layout()

# === Show or Save ===
plt.savefig("/Users/admin/Desktop/Elyazia/testing/accuracy_by_difficulty.png", dpi=300)
plt.show()
