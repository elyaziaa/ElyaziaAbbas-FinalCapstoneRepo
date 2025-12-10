#!/usr/bin/env python3
"""
FINAL improved grouped bar chart:
- Small clean white-space gap between GPT-3.5 and GPT-4o inside each difficulty
- Different green shades for Efficient GPT-3.5 vs GPT-4o
- Percent labels use Efficient model color
- Percent labels never leave frame
- GPT version labels clean & non-overlapping
- Large spacing between Easy and Medium
- Publication-quality layout
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch

# ===============================================================
# Load Data
# ===============================================================

energy_path  = "/Users/admin/Desktop/Elyazia/testing/METRICS/Combined/energy_combined_results.csv"
initial_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Combined/initial_combined_results.csv"

energy_df  = pd.read_csv(energy_path)
initial_df = pd.read_csv(initial_path)

def clean_model(name):
    name = str(name).lower()
    if "4" in name:
        return "GPT-4o"
    elif "35" in name:
        return "GPT-3.5"
    return name

for df in (energy_df, initial_df):
    df["model"] = df["model"].apply(clean_model)
    df["difficulty"] = df["difficulty"].str.capitalize()

# Use only Easy and Medium for RQ3
energy_df  = energy_df[energy_df["difficulty"].isin(["Easy", "Medium"])]
initial_df = initial_df[initial_df["difficulty"].isin(["Easy", "Medium"])]

metrics = ["runtime_ms", "Energy_Consumption_J (J)", "complexity"]
metric_labels = ["Runtime (ms)", "Energy (J)", "Complexity"]

# ===============================================================
# Summaries
# ===============================================================

def summarize(df, phase):
    out = df.groupby(["difficulty","model"])[metrics].mean().reset_index()
    out["phase"] = phase
    return out

init_summary = summarize(initial_df, "Initial")
eff_summary  = summarize(energy_df,  "Efficient")

combined = pd.concat([init_summary, eff_summary])

# Percent change (Efficient vs Initial)
delta = init_summary.merge(
    eff_summary,
    on=["difficulty","model"],
    suffixes=("_init","_eff")
)

for m in metrics:
    delta[f"{m}_pct"] = (
        (delta[f"{m}_eff"] - delta[f"{m}_init"]) / 
         delta[f"{m}_init"]
    ) * 100

# ===============================================================
# Colors (new: distinct greens)
# ===============================================================

# ===============================================================
# Colors (simplified: only blue for Initial, green for Efficient)
# ===============================================================
colors = {
    ("GPT-3.5","Initial"):   "#1f77b4",   # blue
    ("GPT-4o","Initial"):    "#1f77b4",   # blue (same for both models)

    ("GPT-3.5","Efficient"): "#2E7D32",   # unified green (deep)
    ("GPT-4o","Efficient"):  "#2E7D32",   # unified green (same for both)
}


# ===============================================================
# Plot Setup
# ===============================================================

difficulties = ["Easy", "Medium"]

# Extra spacing between difficulty clusters
x = np.array([0, 1.6])

width = 0.18

# WHITE-SPACE GAP INSIDE EACH DIFFICULTY (perfect spacing)
offsets = {
    ("GPT-3.5","Initial"):   -0.34,
    ("GPT-3.5","Efficient"): -0.16,

    #   ← guaranteed white-space gap →

    ("GPT-4o","Initial"):     0.16,
    ("GPT-4o","Efficient"):   0.34,
}

fig, axes = plt.subplots(1, len(metrics), figsize=(17, 6))

# ===============================================================
# Plot Each Metric
# ===============================================================

for ax, metric, label in zip(axes, metrics, metric_labels):

    # Bars --------------------------------------------------------
    for model in ["GPT-3.5", "GPT-4o"]:
        for phase in ["Initial", "Efficient"]:

            sub = combined[
                (combined["model"] == model) &
                (combined["phase"] == phase)
            ]

            vals = [
                sub.loc[sub["difficulty"] == d, metric].values[0]
                for d in difficulties
            ]

            ax.bar(
                x + offsets[(model, phase)],
                vals,
                width,
                color=colors[(model, phase)],
                edgecolor="black",
                alpha=0.97
            )

    # Auto-expand y limit
    ylim_max = combined[metric].max() * 1.40
    ax.set_ylim(0, ylim_max)

    # Percent Labels ---------------------------------------------
    for i, diff in enumerate(difficulties):
        for model in ["GPT-3.5","GPT-4o"]:

            pct = delta.loc[
                (delta["difficulty"] == diff) &
                (delta["model"] == model),
                f"{metric}_pct"
            ].values[0]

            # center between Initial & Efficient
            xp = x[i] + (
                offsets[(model,"Initial")] +
                offsets[(model,"Efficient")]
            ) / 2

            # height of tallest bar for this model
            base = combined.loc[
                (combined["difficulty"] == diff) &
                (combined["model"] == model),
                metric
            ].max()

            # Offset handling so labels never leave frame
            offset_scale = 1.18 if pct > 0 else 1.13
            y = min(base * offset_scale, ylim_max * 0.94)

            sign = "+" if pct > 0 else ""
            ax.text(
                xp, y,
                f"{sign}{pct:.1f}%",
                ha="center", va="bottom",
                fontsize=9,
                color=colors[(model, "Efficient")],  # FIX: efficient color!
                weight="medium"
            )

    # Difficulty tick labels
    ax.set_xticks(x)
    ax.set_xticklabels(difficulties, fontsize=12)

    # GPT labels ABOVE cluster -----------------------------------
    for i, diff in enumerate(difficulties):
        # GPT-3.5 cluster
        x35 = x[i] + (offsets[("GPT-3.5","Initial")] +
                      offsets[("GPT-3.5","Efficient")]) / 2
        ax.text(
            x35, -0.12,
            "GPT-3.5",
            ha="center", va="top",
            transform=ax.get_xaxis_transform(),
            fontsize=10
        )

        # GPT-4o cluster
        x4o = x[i] + (offsets[("GPT-4o","Initial")] +
                      offsets[("GPT-4o","Efficient")]) / 2
        ax.text(
            x4o, -0.12,
            "GPT-4o",
            ha="center", va="top",
            transform=ax.get_xaxis_transform(),
            fontsize=10
        )

    ax.set_title(label, fontsize=14, weight="bold")
    ax.grid(axis="y", linestyle="--", alpha=0.35)

# ===============================================================
# Legend
# ===============================================================

legend_items = [
    Patch(facecolor="#1f77b4", edgecolor="black", label="Initial"),
    Patch(facecolor="#2E7D32", edgecolor="black", label="Energy-Optimized"),
]

fig.legend(
    handles=legend_items,
    loc="upper center",
    ncol=2,
    frameon=False,
    bbox_to_anchor=(0.5, 0.97)
)


plt.tight_layout(rect=[0, 0, 1, 0.88])
plt.show()
