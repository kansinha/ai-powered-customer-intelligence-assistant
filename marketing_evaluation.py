from ai_assistant import ask_assistant
import pandas as pd

# Evaluation version
EVALUATION_VERSION = "v3"

OUTPUT_FILE = "marketing_evaluation_results_v3.csv"


# Marketing recommendation test cases
marketing_test_cases = [
    {
        "id": 15,
        "category": "Customer Retention",
        "question": "How can we retain our Delight customers?"
    },
    {
        "id": 16,
        "category": "Revenue Growth",
        "question": "How can we increase the average order value of Upsell customers?"
    },
    {
        "id": 17,
        "category": "Customer Reactivation",
        "question": "How can we reactivate Re-Engage customers?"
    },
    {
        "id": 18,
        "category": "Marketing Prioritization",
        "question": "If we have a limited marketing budget, which customer segments should we prioritize and why?"
    },
    {
        "id": 19,
        "category": "Marketing Experimentation",
        "question": "Design an A/B test to improve repeat purchases among Nurture customers."
    }
]


# Evaluation criteria
evaluation_criteria = {
    "data_grounding":
        "Uses actual customer and segment metrics",

    "business_relevance":
        "Addresses the business problem",

    "actionability":
        "Provides specific and implementable strategies",

    "measurement":
        "Recommends appropriate KPIs and experiments",

    "analytical_accuracy":
        "Avoids fabricated results and unsupported claims"
}


# Validate AI response
def validate_response(response):

    if not isinstance(response, str):
        return False

    if not response.strip():
        return False

    error_messages = [
        "The AI response could not be completed.",
        "Unable to complete analysis within the request limit."
    ]

    if response.strip() in error_messages:
        return False

    return True


# Collect manual evaluation scores
def get_score(criterion, description):

    while True:

        try:

            score = int(
                input(
                    f"\n{criterion}: {description} (1-5): "
                )
            )

            if 1 <= score <= 5:
                return score

            print("Please enter a score between 1 and 5.")

        except ValueError:

            print("Please enter a valid number.")


# Save evaluation results
def save_results(results):

    df = pd.DataFrame(results)

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )


# Run marketing recommendation evaluation
def run_marketing_evaluation():

    results = []

    for test in marketing_test_cases:

        print("\n" + "=" * 60)
        print(f"Running Test {test['id']}")
        print(f"Category: {test['category']}")
        print(f"Question: {test['question']}")

        response = None

        try:

            response = ask_assistant(test["question"])

            print("\nAI RESPONSE:")
            print(response)

            # Check for incomplete or invalid responses
            if not validate_response(response):

                raise RuntimeError(
                    "Incomplete or invalid AI response."
                )

            print("\n" + "-" * 60)
            print("EVALUATION SCORING")
            print("-" * 60)

            scores = {}

            for criterion, description in evaluation_criteria.items():

                scores[criterion] = get_score(
                    criterion,
                    description
                )

            total_score = sum(scores.values())

            percentage = (total_score / 25) * 100

            # Apply evaluation pass criteria
            if (
                total_score >= 20
                and scores["analytical_accuracy"] >= 4
                and scores["data_grounding"] >= 4
            ):

                status = "PASS"

            else:

                status = "FAIL"

            results.append({
                "version": EVALUATION_VERSION,
                "id": test["id"],
                "category": test["category"],
                "question": test["question"],
                "response": response,
                **scores,
                "total_score": total_score,
                "percentage": percentage,
                "status": status
            })

            print(f"\nTotal Score: {total_score}/25")
            print(f"Percentage: {percentage:.2f}%")
            print(f"Result: {status}")

        except Exception as e:

            print(f"\nError: {e}")

            results.append({
                "version": EVALUATION_VERSION,
                "id": test["id"],
                "category": test["category"],
                "question": test["question"],
                "response": response,
                "error": str(e),
                "status": "ERROR"
            })

        # Save progress after every completed test
        save_results(results)

        print(f"Progress saved to {OUTPUT_FILE}")

    return results


# Print final evaluation summary
def print_marketing_summary(results):

    total_tests = len(results)

    passed = sum(
        1 for r in results if r["status"] == "PASS"
    )

    failed = sum(
        1 for r in results if r["status"] == "FAIL"
    )

    errors = sum(
        1 for r in results if r["status"] == "ERROR"
    )

    valid_results = [
        r for r in results if "total_score" in r
    ]

    average_score = (
        sum(r["total_score"] for r in valid_results)
        / len(valid_results)
        if valid_results else 0
    )

    pass_rate = (
        passed / total_tests * 100
        if total_tests else 0
    )

    print("\n" + "=" * 60)
    print("MARKETING RECOMMENDATION EVALUATION SUMMARY")
    print("=" * 60)

    print(f"Evaluation Version: {EVALUATION_VERSION}")
    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Errors: {errors}")
    print(f"Average Score: {average_score:.2f}/25")
    print(f"Average Quality: {average_score / 25 * 100:.2f}%")
    print(f"Pass Rate: {pass_rate:.2f}%")

    print("\nAVERAGE SCORES BY CRITERION")
    print("-" * 60)

    for criterion in evaluation_criteria:

        criterion_average = (
            sum(r[criterion] for r in valid_results)
            / len(valid_results)
            if valid_results else 0
        )

        print(f"{criterion}: {criterion_average:.2f}/5")

    save_results(results)

    print(f"\nResults saved to {OUTPUT_FILE}")


# Main program
if __name__ == "__main__":

    print("\nAI CUSTOMER INTELLIGENCE ASSISTANT")
    print("MARKETING RECOMMENDATION EVALUATION")
    print(f"Version: {EVALUATION_VERSION}")

    results = run_marketing_evaluation()

    print_marketing_summary(results)