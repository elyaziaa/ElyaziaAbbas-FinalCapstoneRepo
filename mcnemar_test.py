import pandas as pd
from statsmodels.stats.contingency_tables import mcnemar
from pathlib import Path

def run_mcnemar_test(csv_path):
    # Load CSV
    df = pd.read_csv(csv_path)

    # Pivot table: one row per problem, columns = model, value = correctness
    pivot = df.pivot_table(
        index='title_slug',
        columns='model',
        values='correct',
        aggfunc='first'
    )

    # Make sure both models are present
    if not {'gpt-3.5-turbo', 'gpt-4o'}.issubset(pivot.columns):
        print(f"❌ Missing one of the models in {csv_path}")
        return

    # Count outcomes
    a = ((pivot['gpt-3.5-turbo'] == True) & (pivot['gpt-4o'] == True)).sum()
    b = ((pivot['gpt-3.5-turbo'] == True) & (pivot['gpt-4o'] == False)).sum()
    c = ((pivot['gpt-3.5-turbo'] == False) & (pivot['gpt-4o'] == True)).sum()
    d = ((pivot['gpt-3.5-turbo'] == False) & (pivot['gpt-4o'] == False)).sum()

    # Build contingency table
    table = [[a, b],
             [c, d]]

    print("\n=== McNemar Test Report ===")
    print(f"Dataset: {Path(csv_path).stem}")
    print(f"Both solved (a): {a}")
    print(f"Only GPT-3.5 solved (b): {b}")
    print(f"Only GPT-4o solved (c): {c}")
    print(f"Neither solved (d): {d}")
    print(f"Total problems: {a + b + c + d}\n")

    # Run McNemar test (with and without correction)
    result_corr = mcnemar(table, exact=False, correction=True)
    result_raw = mcnemar(table, exact=False, correction=False)

    print(f"χ² (with continuity correction): {result_corr.statistic:.3f}, p = {result_corr.pvalue:.4f}")
    print(f"χ² (without correction): {result_raw.statistic:.3f}, p = {result_raw.pvalue:.4f}")

    if result_corr.pvalue < 0.05:
        print("→ Statistically significant difference (p < 0.05)")
    else:
        print("→ No statistically significant difference (p ≥ 0.05)")

    # Optional: return values for further aggregation
    return {'dataset': Path(csv_path).stem, 'a': a, 'b': b, 'c': c, 'd': d,
            'chi2_corr': result_corr.statistic, 'p_corr': result_corr.pvalue}

if __name__ == "__main__":
    # Example usage for your three datasets:
    datasets = [
        "judge_results/easy/judge_results_easy.csv",
        "judge_results/medium/judge_results_medium.csv"
        # You can add "judge_results/hard/judge_results_hard.csv" later
    ]

    for csv in datasets:
        run_mcnemar_test(csv)
