import math
import pandas as pd


# TOOL 1: METRIC COMPARISON

def compare_metrics(
    metric_name,
    target_name,
    target_value,
    reference_name,
    reference_value
):
    """
    Compare a target metric against a reference metric.
    """

    target_value = float(target_value)
    reference_value = float(reference_value)

    if not all(
        math.isfinite(value)
        for value in [target_value, reference_value]
    ):
        raise ValueError("Metric values must be finite.")

    absolute_difference = target_value - reference_value

    if reference_value == 0:
        percentage_difference = None
    else:
        percentage_difference = (
            absolute_difference / abs(reference_value)
        ) * 100

    if absolute_difference > 0:
        direction = "higher"
    elif absolute_difference < 0:
        direction = "lower"
    else:
        direction = "equal"

    return {
        "metric": metric_name,
        "target": target_name,
        "target_value": target_value,
        "reference": reference_name,
        "reference_value": reference_value,
        "absolute_difference": round(
            absolute_difference, 2
        ),
        "percentage_difference": (
            round(percentage_difference, 2)
            if percentage_difference is not None
            else None
        ),
        "direction": direction
    }


# TOOL 2: SEGMENT RANKING

def rank_segments(
    data,
    segment_column,
    metric_column,
    ascending=False
):
    """
    Rank customer segments based on a selected metric.
    """

    df = pd.DataFrame(data).copy()

    required_columns = [
        segment_column,
        metric_column
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Column '{column}' not found."
            )

    if df.empty:
        raise ValueError("No segment data available.")

    if df[segment_column].isna().any():
        raise ValueError("Segment names cannot be missing.")

    if df[segment_column].duplicated().any():
        raise ValueError("Duplicate segment names found.")

    df[metric_column] = pd.to_numeric(
        df[metric_column],
        errors="raise"
    )

    if not df[metric_column].map(math.isfinite).all():
        raise ValueError(
            "Metric values must be finite."
        )

    df["rank"] = df[metric_column].rank(
        method="min",
        ascending=ascending
    ).astype(int)

    df = df.sort_values(
        ["rank", segment_column]
    ).reset_index(drop=True)

    return df[
        ["rank", segment_column, metric_column]
    ]


# TEST ANALYTICAL TOOLS

if __name__ == "__main__":

    print("\n" + "=" * 60)
    print("TOOL 1: METRIC COMPARISON")
    print("=" * 60)

    result = compare_metrics(
        metric_name="Average Order Value",
        target_name="Upsell",
        target_value=171.08,
        reference_name="Retain",
        reference_value=334.92
    )

    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n" + "=" * 60)
    print("TOOL 2: SEGMENT RANKING")
    print("=" * 60)

    sample_data = [
        {"segment": "Delight", "aov": 637.99},
        {"segment": "Retain", "aov": 334.92},
        {"segment": "Pamper", "aov": 934.20},
        {"segment": "Nurture", "aov": 271.16},
        {"segment": "Re-Engage", "aov": 280.13},
        {"segment": "Upsell", "aov": 171.08}
    ]

    ranking = rank_segments(
        data=sample_data,
        segment_column="segment",
        metric_column="aov",
        ascending=False
    )

    print("\nSegments ranked by Average Order Value:")
    print(ranking.to_string(index=False))