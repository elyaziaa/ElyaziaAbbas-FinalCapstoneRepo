#!/usr/bin/env python3
"""
verdict_distribution_models_clean.py
----------------------------------------------------------
Shows GPT-3.5 Turbo vs GPT-4o verdict distributions
across difficulties — with clear colors, non-overlapping
numeric labels, and a visible side legend.
----------------------------------------------------------
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import itertools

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

# === Clean up model names ===
data["model"] = data["model"].replace({
    "gpt-3.5-turbo": "GPT-3.5 Turbo",
    "gpt-4o": "GPT-4o"
})

# === Combine difficulty + model for clearer x-axis ===
data["category"] = data["difficulty"] + " (" + data["model"] + ")"

# === Order categories ===
difficulty_order = ["Easy", "Medium", "Hard"]
model_order = ["GPT-3.5 Turbo", "GPT-4o"]
cat_order = [f"{d} ({m})" for d in difficulty_order for m in model_order]
data["category"] = pd.Categorical(data["category"], categories=cat_order, ordered=True)

# === Define strong, intuitive colors ===
base_palette = {
    "Accepted": "#2ecc71",             # Green
    "Wrong Answer": "#e74c3c",         # Red
    "Runtime Error": "#3498db",        # Blue
    "Time Limit Exceeded": "#e67e22",  # Orange
    "Compilation Error": "#f1c40f",    # Yellow
    "Memory Limit Exceeded": "#9b59b6" # Purple
}

# Handle any new/unseen verdicts
fallback_colors = itertools.cycle(sns.color_palette("pastel"))
for v in data["verdict"].unique():
    if v not in base_palette:
        base_palette[v] = next(fallback_colors)

# === Debug info ===
print("🧠 Unique verdicts:", list(data["verdict"].unique()))

# === Plot setup ===
sns.set(style="whitegrid", font_scale=1.2)
plt.figure(figsize=(13, 7))

bar_plot = sns.histplot(
    data=data,
    x="category",
    hue="verdict",
    multiple="stack",
    palette=base_palette,
    edgecolor="black",
    shrink=0.8
)

# === Remove vertical grid lines, keep horizontal ===
bar_plot.grid(axis="x", visible=False)
bar_plot.grid(axis="y", visible=True)

# === Clean numeric labels ===
for container in bar_plot.containers:
    labels = [int(h) if h > 0.9 else "" for h in container.datavalues]
    bar_plot.bar_label(
        container,
        labels=labels,
        fmt="%d",
        label_type="center",
        fontsize=9,
        color="black",
        padding=2
    )

# === Title and labels ===
plt.title("Verdict Distribution Across Difficulties for GPT-3.5 Turbo vs GPT-4o", pad=15)
plt.xlabel("Problem Difficulty × Model")
plt.ylabel("Number of Problems")
plt.xticks(rotation=25)

# === Legend on the right ===
handles, labels = bar_plot.get_legend_handles_labels()
if handles and labels:
    plt.legend(
        handles=handles,
        labels=labels,
        title="Verdict Type",
        bbox_to_anchor=(1.02, 1),
        loc="upper left",
        borderaxespad=0,
        frameon=True,
        fontsize=11,
        title_fontsize=12
    )

# === Spacing fixes ===
plt.tight_layout(rect=[0, 0, 0.83, 1])
plt.savefig("/Users/admin/Desktop/Elyazia/testing/verdict_distribution_models_clean.png",
            dpi=300, bbox_inches="tight")
plt.show()
