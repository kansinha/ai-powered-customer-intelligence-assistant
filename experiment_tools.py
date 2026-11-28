import math

from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize


def calculate_sample_size(
    baseline_rate,
    target_rate,
    available_customers=None,
    alpha=0.05,
    power=0.80
):
    """
    Calculate the sample size required for a
    two-group A/B test comparing proportions.

    Assumes equal allocation and a two-sided test.
    """

    # Validate inputs
    if not 0 < baseline_rate < 1:
        raise ValueError(
            "Baseline rate must be between 0 and 1."
        )

    if not 0 < target_rate < 1:
        raise ValueError(
            "Target rate must be between 0 and 1."
        )

    if baseline_rate == target_rate:
        raise ValueError(
            "Baseline and target rates must differ."
        )

    if not 0 < alpha < 1:
        raise ValueError("Invalid significance level.")

    if not 0 < power < 1:
        raise ValueError("Invalid statistical power.")

    if available_customers is not None:
        if (
            not isinstance(available_customers, int)
            or available_customers < 0
        ):
            raise ValueError(
                "Available customers must be a non-negative integer."
            )

    # Calculate effect size
    effect_size = abs(
        proportion_effectsize(
            baseline_rate,
            target_rate
        )
    )

    # Calculate required sample size
    analysis = NormalIndPower()

    sample_per_group = math.ceil(
        analysis.solve_power(
            effect_size=effect_size,
            alpha=alpha,
            power=power,
            ratio=1.0,
            alternative="two-sided"
        )
    )

    total_required = sample_per_group * 2

    result = {
        "baseline_rate_pct": round(
            baseline_rate * 100, 2
        ),

        "target_rate_pct": round(
            target_rate * 100, 2
        ),

        "absolute_lift_pp": round(
            (target_rate - baseline_rate) * 100, 2
        ),

        "relative_lift_pct": round(
            (target_rate - baseline_rate)
            / baseline_rate * 100, 2
        ),

        "significance_level": alpha,
        "statistical_power": power,
        "allocation": "50/50",
        "test_type": "two-sided",

        "required_per_group": sample_per_group,
        "total_required_customers": total_required
    }

    # Check experiment feasibility
    if available_customers is not None:

        result["available_customers"] = available_customers

        result["experiment_feasible"] = (
            available_customers >= total_required
        )

        result["additional_customers_needed"] = max(
            0,
            total_required - available_customers
        )

    return result


# TEST THE FUNCTION

if __name__ == "__main__":

    print("=" * 60)
    print("A/B TEST SAMPLE SIZE AND FEASIBILITY")
    print("=" * 60)

    result = calculate_sample_size(
        baseline_rate=0.10,
        target_rate=0.13,
        available_customers=2354,
        alpha=0.05,
        power=0.80
    )

    for key, value in result.items():
        print(f"{key}: {value}")