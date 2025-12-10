#!/usr/bin/env python3
"""
verdict_stackedbar_energy_efficient_fixed.py
----------------------------------------------------------
Shows verdict distributions for GPT-3.5 Turbo vs GPT-4o
across Easy, Medium, and Hard problems (energy-efficient runs).

Automatically normalizes model names like 'gpt35' → 'gpt-3.5-turbo'
and ensures all difficulties appear.
----------------------------------------------------------
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import itertools

# === Load datasets ===
paths = {
    "Easy": "/Users/admin/Desktop/Elyazia/testing/EE1/judge_results/easy/judge_results_easy.csv",
    "Medium": "/Users/admin/Desktop/Elyazia/testing/EE1/judge_results/medium/judge_results_medium.csv",
    "Hard": "/Users/admin/Desktop/Elyazia/testing/EE1/judge_results/hard/judge_results_hard.csv",
}

dfs = []
for difficulty, path in paths.items():
    try:
        df = pd.read_csv(path, on_bad_lines="skip")
        df["difficulty"] = difficulty
        df.columns = df.columns.str.strip().str.lower()
        dfs.append(df)
    except Exception as e:
        print(f"⚠️ Skipped {path} due to read error: {e}")

if not dfs:
    print("❌ No data loaded.")
    exit()

data = pd.concat(dfs, ignore_index=True)

# === Normalize model names ===
data["model"] = data["model"].str.strip().str.lower()
model_map = {
    "gpt35": "GPT-3.5 Turbo",
    "gpt-3.5-turbo": "GPT-3.5 Turbo",
    "gpt_3_5_turbo": "GPT-3.5 Turbo",
    "gpt-4o": "GPT-4o",
    "gpt4o": "GPT-4o"
}
data["model"] = data["model"].map(model_map).fillna(data["model"])

# === Combine difficulty + model ===
data["category"] = data["difficulty"] + " (" + data["model"] + ")"

# === Sort order ===
difficulty_order = ["Easy", "Medium", "Hard"]
model_order = ["GPT-3.5 Turbo", "GPT-4o"]
cat_order = [f"{d} ({m})" for d in difficulty_order for m in model_order]

data["category"] = pd.Categorical(data["category"], categories=cat_order, ordered=True)

# === Debug ===
print("\n✅ Data loaded successfully!")
print("Difficulties:", data["difficulty"].unique())
print("Models:", data["model"].unique())
print("Verdicts:", data["verdict"].unique())
print("Counts:\n", data["difficulty"].value_counts())

# === Color palette ===
base_palette = {
    "Accepted": "#2ecc71",
    "Wrong Answer": "#e74c3c",
    "Runtime Error": "#3498db",
    "Time Limit Exceeded": "#e67e22",
    "Compilation Error": "#f1c40f",
    "Memory Limit Exceeded": "#9b59b6"
}
fallback = itertools.cycle(sns.color_palette("pastel"))
for v in data["verdict"].unique():
    if v not in base_palette:
        base_palette[v] = next(fallback)

# === Aggregate unique problems ===
data = data.drop_duplicates(subset=["question_id", "model"])
counts = (
    data.groupby(["difficulty", "model", "verdict"])["question_id"]
    .nunique()
    .reset_index(name="count")
)
counts["category"] = counts["difficulty"] + " (" + counts["model"] + ")"
counts["category"] = pd.Categorical(counts["category"], categories=cat_order, ordered=True)
counts = counts.sort_values("category")

# === Plot ===
sns.set(style="whitegrid", font_scale=1.2)
plt.figure(figsize=(13, 7))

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

# === Add labels ===
for container in bar_plot.containers:
    labels = [int(h) if h > 0.9 else "" for h in container.datavalues]
    bar_plot.bar_label(container, labels=labels, fontsize=9, color="black")

plt.title("Verdict Distribution Across Difficulties for GPT-3.5 Turbo vs GPT-4o (Energy-Efficient Prompts)", pad=15)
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
plt.savefig("/Users/admin/Desktop/Elyazia/testing/verdict_stackedbar_energy_efficient_fixed.png", dpi=300, bbox_inches="tight")
plt.show()
