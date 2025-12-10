import os
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

# --- Config ---
DATA_DIR = "judge_results"  # top-level folder

# --- Load CSVs from subfolders ---
def load_results(data_dir):
    dfs = []
    for root, _, files in os.walk(data_dir):  # walk through subfolders
        for fname in files:
            if fname.endswith(".csv"):
                path = os.path.join(root, fname)
                df = pd.read_csv(path)
                dfs.append(df)
    if not dfs:
        raise FileNotFoundError(f"No CSV files found under {data_dir}")
    return pd.concat(dfs, ignore_index=True)

# --- Run z-test ---
def run_ztest(df_subset, label="All"):
    results = {}
    for model in ["gpt-3.5-turbo", "gpt-4o"]:
        successes = df_subset[(df_subset["model"] == model) & (df_subset["correct"] == True)].shape[0]
        total = df_subset[df_subset["model"] == model].shape[0]
        results[model] = (successes, total)

    count = [results["gpt-3.5-turbo"][0], results["gpt-4o"][0]]
    nobs = [results["gpt-3.5-turbo"][1], results["gpt-4o"][1]]

    if all(n > 0 for n in nobs):
        stat, pval = proportions_ztest(count, nobs)
    else:
        stat, pval = None, None

    return {
        "Subset": label,
        "gpt-3.5-turbo": f"{count[0]}/{nobs[0]} ({count[0]/nobs[0]:.2%})" if nobs[0] > 0 else "N/A",
        "gpt-4o": f"{count[1]}/{nobs[1]} ({count[1]/nobs[1]:.2%})" if nobs[1] > 0 else "N/A",
        "z-stat": stat,
        "p-value": pval
    }

# --- Main ---
def main():
    df = load_results(DATA_DIR)

    results = []
    for difficulty in ["Easy", "Medium", "Hard"]:
        results.append(run_ztest(df[df["difficulty"] == difficulty], difficulty))
    results.append(run_ztest(df, "Overall"))

    results_df = pd.DataFrame(results)
    print("\nTwo-Proportion Z-Test Results:\n")
    print(results_df.to_string(index=False))

if __name__ == "__main__":
    main()



# 🔹 Easy subset

# GPT-3.5-turbo: 6/10 = 60%

# GPT-4o: 8/10 = 80%

# z-stat = -0.98, p-value = 0.33
# 👉 GPT-4o looks better (80% vs 60%), but the p-value > 0.05, so the difference is not statistically significant. It could just be chance given only 10 problems.

# 🔹 Medium subset

# GPT-3.5-turbo: 4/40 = 10%

# GPT-4o: 8/40 = 20%

# z-stat = -1.25, p-value = 0.21
# 👉 Again GPT-4o did better, but with p > 0.05 we can’t say it’s significant. With 40 problems each, the gap (10% vs 20%) isn’t strong enough yet.