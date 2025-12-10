import pandas as pd
import sys

def analyze_judge_results(file_path):
    # Load the CSV
    df = pd.read_csv(file_path)

    # Count number of problems solved correctly by each LLM
    correct_counts = df[df["correct"]].groupby("model")["title_slug"].nunique()

    # Unique problems solved correctly by each LLM
    problems_by_llm = df[df["correct"]].groupby("model")["title_slug"].apply(set)

    # Problems solved by both
    both_solved = set.intersection(*problems_by_llm) if len(problems_by_llm) > 1 else set()

    # Problems solved only by one
    unique_solved = {model: problems - both_solved for model, problems in problems_by_llm.items()}

    # Total unique problems sent
    total_unique = df["title_slug"].nunique()

    # Print results
    print("\n=== Judge Results Analysis ===")
    print("✅ Correct counts:")
    for model, count in correct_counts.items():
        print(f"  {model}: {count}")

    print(f"\n🤝 Problems both could solve ({len(both_solved)}):")
    for problem in both_solved:
        print(f"  - {problem}")

    print("\n🔵 Problems solved by only one LLM:")
    for model, problems in unique_solved.items():
        if problems:
            print(f"  {model}:")
            for p in problems:
                print(f"    - {p}")
        else:
            print(f"  {model}: None unique")

    print(f"\n📊 Total unique problems sent: {total_unique}\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyze_results.py <path_to_csv>")
    else:
        analyze_judge_results(sys.argv[1])
