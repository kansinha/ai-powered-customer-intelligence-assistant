from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# 1. Define file paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

FILES = {
    "V1": PROJECT_ROOT / "marketing_evaluation_baseline_v1.csv",
    "V2": PROJECT_ROOT / "marketing_evaluation_results_v2.csv",
    "V3": PROJECT_ROOT / "marketing_evaluation_results_v3.csv"
}

OUTPUT_DIR = PROJECT_ROOT / "evaluation_reports"
OUTPUT_DIR.mkdir(exist_ok=True)


# --------------------------------------------------
# 2. Load evaluation results
# --------------------------------------------------

evaluations = {}

for version, file_path in FILES.items():

    if not file_path.exists():
        raise FileNotFoundError(f"Missing file: {file_path}")

    evaluations[version] = pd.read_csv(file_path)

    print(f"{version} loaded successfully.")


# --------------------------------------------------
# 3. Overall performance comparison
# --------------------------------------------------

summary_rows = []

for version, df in evaluations.items():

    total_tests = len(df)
    passed = df["status"].eq("PASS").sum()
    failed = df["status"].eq("FAIL").sum()
    errors = df["status"].eq("ERROR").sum()

    summary_rows.append({
        "version": version,
        "total_tests": total_tests,
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "average_score": round(df["total_score"].mean(), 2),
        "average_quality_pct": round(df["percentage"].mean(), 2),
        "pass_rate_pct": round(passed / total_tests * 100, 2)
    })

summary = pd.DataFrame(summary_rows)


# --------------------------------------------------
# 4. Individual test comparison
# --------------------------------------------------

test_comparison = None

for version, df in evaluations.items():

    selected = df[
        ["id", "category", "total_score", "percentage", "status"]
    ].copy()

    selected = selected.rename(columns={
        "total_score": f"{version}_score",
        "percentage": f"{version}_quality_pct",
        "status": f"{version}_status"
    })

    if test_comparison is None:
        test_comparison = selected

    else:
        test_comparison = test_comparison.merge(
            selected,
            on=["id", "category"],
            how="outer",
            validate="one_to_one"
        )

test_comparison["V1_to_V2_improvement_pp"] = (
    test_comparison["V2_quality_pct"]
    - test_comparison["V1_quality_pct"]
)

test_comparison["V2_to_V3_improvement_pp"] = (
    test_comparison["V3_quality_pct"]
    - test_comparison["V2_quality_pct"]
)

test_comparison["V1_to_V3_improvement_pp"] = (
    test_comparison["V3_quality_pct"]
    - test_comparison["V1_quality_pct"]
)


# --------------------------------------------------
# 5. Evaluation criteria comparison
# --------------------------------------------------

criteria = [
    "data_grounding",
    "business_relevance",
    "actionability",
    "measurement",
    "analytical_accuracy"
]

criteria_comparison = pd.DataFrame({
    "criterion": criteria
})

for version, df in evaluations.items():

    criteria_comparison[version] = [
        round(df[criterion].mean(), 2)
        for criterion in criteria
    ]

criteria_comparison["V1_to_V3_improvement"] = (
    criteria_comparison["V3"]
    - criteria_comparison["V1"]
).round(2)


# --------------------------------------------------
# 6. Save comparison reports
# --------------------------------------------------

summary.to_csv(
    OUTPUT_DIR / "evaluation_summary_comparison.csv",
    index=False
)

test_comparison.to_csv(
    OUTPUT_DIR / "evaluation_test_comparison.csv",
    index=False
)

criteria_comparison.to_csv(
    OUTPUT_DIR / "evaluation_criteria_comparison.csv",
    index=False
)


# --------------------------------------------------
# 7. Visualization: Overall recommendation quality
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.bar(
    summary["version"],
    summary["average_quality_pct"],
    color=["#94A3B8", "#64748B", "#2563EB"],
    width=0.55
)

ax.bar_label(
    bars,
    labels=[
        f"{value:.1f}%"
        for value in summary["average_quality_pct"]
    ],
    padding=5,
    fontsize=12
)

ax.set_title(
    "AI Recommendation Quality Across Versions",
    fontsize=15,
    fontweight="bold"
)

ax.set_ylabel("Average Quality Score (%)")
ax.set_ylim(0, 100)

ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()

fig.savefig(
    OUTPUT_DIR / "recommendation_quality.png",
    dpi=200,
    bbox_inches="tight"
)

plt.close(fig)


# --------------------------------------------------
# 8. Visualization: Evaluation criteria
# --------------------------------------------------

plot_data = criteria_comparison.set_index("criterion")[
    ["V1", "V2", "V3"]
]

plot_data.index = [
    "Data Grounding",
    "Business Relevance",
    "Actionability",
    "Measurement",
    "Analytical Accuracy"
]

ax = plot_data.plot(
    kind="barh",
    figsize=(11, 7),
    color=["#94A3B8", "#64748B", "#2563EB"],
    width=0.75
)

ax.set_title(
    "AI Performance by Evaluation Criterion",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Average Score (out of 5)")
ax.set_ylabel("")
ax.set_xlim(0, 5.5)
ax.invert_yaxis()

for container in ax.containers:
    ax.bar_label(container, fmt="%.1f", padding=3)

ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "evaluation_criteria_comparison.png",
    dpi=200,
    bbox_inches="tight"
)

plt.close()


# --------------------------------------------------
# 9. Print final results
# --------------------------------------------------

print("\n" + "=" * 70)
print("OVERALL EVALUATION COMPARISON")
print("=" * 70)

print(summary.to_string(index=False))

print("\n" + "=" * 70)
print("INDIVIDUAL TEST COMPARISON")
print("=" * 70)

print(test_comparison.to_string(index=False))

print("\n" + "=" * 70)
print("EVALUATION CRITERIA COMPARISON")
print("=" * 70)

print(criteria_comparison.to_string(index=False))

print("\nAll comparison reports generated successfully!")
print(f"Reports saved to: {OUTPUT_DIR}")