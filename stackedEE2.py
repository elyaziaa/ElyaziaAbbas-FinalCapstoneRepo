#!/usr/bin/env python3
"""
verdict_stackedbar_energy_efficient_EE2_manual.py
----------------------------------------------------------
Manual stacked bar chart comparing GPT-3.5 vs GPT-4o
for Easy and Medium problems in the EE2 dataset.
----------------------------------------------------------
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import itertools

# === File paths ===
paths = {
    "Easy": "/Users/admin/Desktop/Elyazia/testing/EE2/judge_results/energy-efficient/easy/judge_results_easy.csv",
    "Medium": "/Users/admin/Desktop/Elyazia/testing/EE2/judge_results/energy-efficient/medium/judge_results_medium.csv",
}

dfs = []
for difficulty, path in paths.items():
    try:
        df = pd.read_csv(path)
        df["difficulty"] = difficulty
        df.columns = df.columns.str.strip().str.lower()
        dfs.append(df)
    except Exception as e:
        print(f"⚠️ Error reading {path}: {e}")

if not dfs:
    raise SystemExit("❌ No data loaded.")

data = pd.concat(dfs, ignore_index=True)

# === Normalize model names ===
data["model"] = data["model"].str.strip().str.lower()
model_map = {
    "gpt35": "GPT-3.5 Turbo",
    "gpt-3.5-turbo": "GPT-3.5 Turbo",
    "gpt4o": "GPT-4o",
    "gpt-4o": "GPT-4o"
}
data["model"] = data["model"].map(model_map).fillna(data["model"])

# === Drop duplicates ===
data = data.drop_duplicates(subset=["title", "model"])

# === Aggregate ===
counts = (
    data.groupby(["difficulty", "model", "verdict"])
    .size()
    .reset_index(name="count")
)

# === Category ordering ===
counts["category"] = counts["difficulty"] + " (" + counts["model"] + ")"
difficulty_order = ["Easy", "Medium"]
model_order = ["GPT-3.5 Turbo", "GPT-4o"]
cat_order = [f"{d} ({m})" for d in difficulty_order for m in model_order]
counts["category"] = pd.Categorical(counts["category"], cat_order, ordered=True)
counts = counts.sort_values("category")

# === Colors ===
base_palette = {
    "Accepted": "#2ecc71",
    "Wrong Answer": "#e74c3c",
    "Runtime Error": "#3498db",
    "Time Limit Exceeded": "#e67e22",
    "Compilation Error": "#f1c40f",
    "Memory Limit Exceeded": "#9b59b6"
}
fallback_colors = itertools.cycle(sns.color_palette("pastel"))
for v in counts["verdict"].unique():
    if v not in base_palette:
        base_palette[v] = next(fallback_colors)

# === Plot ===
sns.set(style="whitegrid", font_scale=1.2)
plt.figure(figsize=(10, 6))

bar_plot = sns.histplot(
    data=counts,
    x="category",
    weights="count",
    hue="verdict",
    multiple="stack",
    palette=base_palette,
    edgecolor="black",
    shrink=0.8
)

# === Remove vertical grid lines ===
bar_plot.grid(axis="x", visible=False)
bar_plot.grid(axis="y", visible=True)

# === Labels ===
for container in bar_plot.containers:
    labels = [int(h) if h > 0.5 else "" for h in container.datavalues]
    bar_plot.bar_label(container, labels=labels, fontsize=9, color="black")

plt.title("Verdict Distribution Across Easy & Medium Problems\nWhen LLMs Are Passed Correct Solutions and Asked for Energy-Efficient Outputs", pad=15)
plt.xlabel("Problem Difficulty × Model")
plt.ylabel("Number of Problems")
plt.xticks(rotation=25)

# === Legend ===
handles, labels = bar_plot.get_legend_handles_labels()
if handles and labels:
    plt.legend(
        handles=handles,
        labels=labels,
        title="Verdict Type",
        bbox_to_anchor=(1.02, 1),
        loc="upper left",
        fontsize=11,
        title_fontsize=12,
        frameon=True
    )

plt.tight_layout(rect=[0, 0, 0.83, 1])
plt.savefig("/Users/admin/Desktop/Elyazia/testing/verdict_stackedbar_energy_efficient_EE2_manual.png", dpi=300, bbox_inches="tight")
plt.show()
