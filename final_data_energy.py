#!/usr/bin/env python3
"""
final_data_initial.py
---------------------------------------------------------
Combines Initial runtime and complexity data only.
Power metrics are left blank since Initial has no power file.
Adds runtime in milliseconds for readability.
---------------------------------------------------------
"""

import pandas as pd
from pathlib import Path

# ====== File Paths ======
runtime_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Initial/MetricsData/Runtime/initial_timeit_results.csv"
complexity_easy_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Energy/MetricsData/Complexity/energy_efficient_easy_complexity.csv"
complexity_medium_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Energy/MetricsData/Complexity/energy_efficient_medium_complexity.csv"

output_path = "/Users/admin/Desktop/Elyazia/testing/METRICS/Combined/initial_combined_results.csv"

# ====== Load CSVs ======
def safe_read_csv(path):
    try:
        df = pd.read_csv(path)
        print(f"✅ Loaded: {path} ({len(df)} rows)")
        return df
    except Exception as e:
        print(f"⚠️ Error loading {path}: {e}")
        return pd.DataFrame()

runtime_df = safe_read_csv(runtime_path)
complexity_easy = safe_read_csv(complexity_easy_path)
complexity_medium = safe_read_csv(complexity_medium_path)

# ====== Prepare Runtime Data ======
runtime_df = runtime_df.rename(columns={
    "problem_slug": "slug",
    "avg_time_seconds": "runtime_s"
})
runtime_df["key"] = runtime_df["slug"].str.replace(".py", "", regex=False)
runtime_df["source"] = "Initial"
runtime_df["runtime_ms"] = runtime_df["runtime_s"] * 1000

# ====== Merge Complexity ======
complexity_df = pd.concat([complexity_easy, complexity_medium], ignore_index=True)
complexity_df["key"] = complexity_df["file"].str.extract(r"([^/]+)\.py$")[0]
complexity_df["complexity"] = pd.to_numeric(complexity_df["complexity"], errors="coerce")

merged_df = pd.merge(runtime_df, complexity_df[["key", "complexity"]], on="key", how="left")

# ====== Add Empty Power Columns ======
merged_df["Avg_CPU_W"] = None
merged_df["Avg_GPU_W"] = None
merged_df["Avg_Total_W"] = None
merged_df["Energy_Consumption_J (J)"] = None

# ====== Select Columns ======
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
