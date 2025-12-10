#!/usr/bin/env python3
"""
final_data_initial.py
---------------------------------------------------------
Merges Initial runtime, power, and complexity data.

Computes:
    Energy_Consumption_J (J) = Avg_Total_W × runtime_s
Adds human-readable runtime in milliseconds (ms).
---------------------------------------------------------
"""

import pandas as pd
from pathlib import Path

# ====== File Paths ======
runtime_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Initial/MetricsData/Runtime/initial_timeit_results.csv"
power_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Initial/summary_initial.csv"
complexity_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Initial/MetricsData/Cyclomatic/correct_solutions_easy_complexity.csv"

output_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Combined/initial_combined_results.csv"

# ====== Load CSVs Safely ======
def safe_read_csv(path):
    try:
        df = pd.read_csv(path)
        print(f"✅ Loaded: {path} ({len(df)} rows)")
        return df
    except Exception as e:
        print(f"⚠️ Error loading {path}: {e}")
        return pd.DataFrame()

runtime_df = safe_read_csv(runtime_path)
power_df = safe_read_csv(power_path)
complexity_df = safe_read_csv(complexity_path)

# ====== Prepare Runtime Data ======
runtime_df = runtime_df.rename(columns={
    "problem_slug": "slug",
    "avg_time_seconds": "runtime_s"
})
runtime_df["key"] = runtime_df["slug"].str.replace(".py", "", regex=False)
runtime_df["source"] = "Initial"

# ====== Prepare Power Data ======
power_df = power_df.rename(columns={"Avg_Energy_J": "Avg_Total_W_duplicate"})
power_df["key"] = power_df["Filename"].str.replace(".py", "", regex=False)

# ====== Merge Runtime + Power ======
merged_df = pd.merge(runtime_df, power_df, on="key", how="inner")

# ====== Compute Energy & Convert Runtime ======
merged_df["Energy_Consumption_J (J)"] = merged_df["Avg_Total_W"] * merged_df["runtime_s"]
merged_df["runtime_ms"] = merged_df["runtime_s"] * 1000

# ====== Prepare Complexity Data ======
# Extract only the filename part for matching
complexity_df["key"] = complexity_df["file"].str.extract(r"([^/]+)\.py$")[0]
complexity_df["complexity"] = pd.to_numeric(complexity_df["complexity"], errors="coerce")

# ====== Merge Complexity ======
merged_df = pd.merge(merged_df, complexity_df[["key", "complexity"]], on="key", how="left")

# ====== Select Final Columns ======
final_df = merged_df[[
    "slug", "difficulty", "model", "source",
    "runtime_s", "runtime_ms",
    "Avg_CPU_W", "Avg_GPU_W", "Avg_Total_W",
    "Energy_Consumption_J (J)", "complexity"
]]

# ====== Save ======
Path(output_path).parent.mkdir(parents=True, exist_ok=True)
final_df.to_csv(output_path, index=False)

print(f"\n✅ Initial results saved → {output_path}")
print(final_df.head(10))
