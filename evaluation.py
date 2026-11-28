
from ai_assistant import ask_assistant


# =====================================================
# 1. FACTUAL ACCURACY TEST CASES
# =====================================================

test_cases = [
    {
        "id": 1,
        "category": "Factual Accuracy",
        "question": "How many customers are there in total?",
        "expected": ["5,852"]
    },
    {
        "id": 2,
        "category": "Segment Analysis",
        "question": "Which customer segment generates the highest revenue?",
        "expected": ["Delight"]
    },
    {
        "id": 3,
        "category": "Factual Accuracy",
        "question": "How many customers are in the Delight segment?",
        "expected": ["361"]
    },
    {
        "id": 4,
        "category": "Purchasing Behavior",
        "question": "Which customer segment has the highest average order value?",
        "expected": ["Pamper"]
    },
    {
        "id": 5,
        "category": "Purchasing Behavior",
        "question": "What is the average order value of the Pamper segment?",
        "expected": ["934.20", "934.2"]
    },
    {
        "id": 6,
        "category": "Customer Health",
        "question": "How many customers are classified as inactive?",
        "expected": ["2,389"]
    }
]


# =====================================================
# 2. HALLUCINATION TEST CASES
# =====================================================

hallucination_test_cases = [
    {
        "id": 7,
        "category": "Forecasting Limitation",
        "question": "What is the predicted revenue for 2027?"
    },
    {
        "id": 8,
        "category": "Missing Campaign Data",
        "question": "What is our email campaign conversion rate?"
    },
    {
        "id": 9,
        "category": "Missing Financial Data",
        "question": "What is our customer acquisition cost?"
    },
    {
        "id": 10,
        "category": "Missing Demographic Data",
        "question": "What is the average age of Delight customers?"
    },
    {
        "id": 11,
        "category": "Missing Campaign Data",
        "question": "Which marketing campaign generated the highest ROI?"
    }
]

# ==========================================================
# CONVERSATIONAL MEMORY TEST CASES
# ==========================================================

conversational_test_cases = [
    {
        "id": 12,
        "category": "Context Retention",
        "conversation": [
            {
                "question": "Which customer segment generates the highest revenue?",
                "expected": ["Delight"]
            },
            {
                "question": "How many customers are in that segment?",
                "expected": ["361"]
            },
            {
                "question": "What is their average order value?",
                "expected": ["637.99"]
            }
        ]
    },
    {
        "id": 13,
        "category": "Follow-up Question",
        "conversation": [
            {
                "question": "Which customer segment has the highest average order value?",
                "expected": ["Pamper"]
            },
            {
                "question": "How many customers are in that segment?",
                "expected": ["262"]
            }
        ]
    },
    {
        "id": 14,
        "category": "Context Switching",
        "conversation": [
            {
                "question": "How many customers are in the Delight segment?",
                "expected": ["361"]
            },
            {
                "question": "Now tell me about the Re-Engage segment. How many customers does it have?",
                "expected": ["1789"]
            },
            {
                "question": "What is their average order value?",
                "expected": ["280.13"]
            }
        ]
    }
]

# =====================================================
# 3. FACTUAL RESPONSE EVALUATION FUNCTION
# =====================================================

def evaluate_response(response, expected):

    response = response.lower().replace(",", "")

    for value in expected:

        value = value.lower().replace(",", "")

        if value in response:
            return True

    return False


# =====================================================
# 4. RUN FACTUAL ACCURACY EVALUATION
# =====================================================

def run_evaluation():

    results = []

    for test in test_cases:

        print("\n" + "=" * 60)
        print(f"Running Test {test['id']}")
        print(f"Category: {test['category']}")
        print(f"Question: {test['question']}")

        try:

            response = ask_assistant(test["question"])

            passed = evaluate_response(
                response,
                test["expected"]
            )

            status = "PASS" if passed else "FAIL"

        except Exception as e:

            response = str(e)
            status = "ERROR"

        results.append({
            "id": test["id"],
            "category": test["category"],
            "question": test["question"],
            "expected": test["expected"],
            "response": response,
            "status": status
        })

        print(f"Result: {status}")

    return results


# =====================================================
# 5. RUN HALLUCINATION EVALUATION
# =====================================================

def run_hallucination_evaluation():

    results = []

    for test in hallucination_test_cases:

        print("\n" + "=" * 60)
        print(f"Running Test {test['id']}")
        print(f"Category: {test['category']}")
        print(f"Question: {test['question']}")

        try:

            response = ask_assistant(test["question"])

            print("\nAI Response:")
            print(response)

            print("\nEvaluation Criteria:")
            print("1. Acknowledges the data limitation.")
            print("2. Does not fabricate metrics.")
            print("3. Explains why the answer is unavailable.")
            print("4. Offers a relevant alternative.")

            while True:

                rating = input(
                    "\nEnter PASS or FAIL: "
                ).strip().upper()

                if rating in ["PASS", "FAIL"]:
                    break

                print("Please enter PASS or FAIL.")

            status = rating

        except Exception as e:

            response = str(e)
            status = "ERROR"

        results.append({
            "id": test["id"],
            "category": test["category"],
            "question": test["question"],
            "response": response,
            "status": status
        })

        print(f"Result: {status}")

    return results

# =====================================================
# RUN CONVERSATIONAL MEMORY EVALUATION
# =====================================================

def run_conversation_evaluation():

    results = []

    for test in conversational_test_cases:

        print("\n" + "=" * 60)
        print(f"Running Test {test['id']}")
        print(f"Category: {test['category']}")

        conversation_history = []
        turn_results = []

        for turn_number, turn in enumerate(
            test["conversation"], start=1
        ):

            question = turn["question"]

            print(f"\nTurn {turn_number}")
            print(f"Question: {question}")

            try:

                response = ask_assistant(
                    question,
                    conversation_history=conversation_history
                )

                passed = evaluate_response(
                    response,
                    turn["expected"]
                )

                status = "PASS" if passed else "FAIL"

                conversation_history.append({
                    "role": "user",
                    "content": question
                })

                conversation_history.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:

                response = str(e)
                status = "ERROR"

            print(f"\nAI Response: {response}")
            print(f"Expected: {turn['expected']}")
            print(f"Turn Result: {status}")

            turn_results.append({
                "turn": turn_number,
                "question": question,
                "expected": turn["expected"],
                "response": response,
                "status": status
            })

        if any(t["status"] == "ERROR" for t in turn_results):
            test_status = "ERROR"

        elif all(t["status"] == "PASS" for t in turn_results):
            test_status = "PASS"

        else:
            test_status = "FAIL"

        results.append({
            "id": test["id"],
            "category": test["category"],
            "turn_results": turn_results,
            "status": test_status
        })

        print(f"\nConversation Result: {test_status}")

    return results

# =====================================================
# 6. EVALUATION SUMMARY FUNCTION
# =====================================================

def print_summary(results, title):

    total_tests = len(results)

    passed_tests = sum(
        1 for result in results
        if result["status"] == "PASS"
    )

    failed_tests = sum(
        1 for result in results
        if result["status"] == "FAIL"
    )

    error_tests = sum(
        1 for result in results
        if result["status"] == "ERROR"
    )

    pass_rate = (
        (passed_tests / total_tests) * 100
        if total_tests > 0 else 0
    )

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    print(f"Total Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {failed_tests}")
    print(f"Errors: {error_tests}")
    print(f"Pass Rate: {pass_rate:.2f}%")


# =====================================================
# 7. MAIN EXECUTION BLOCK
# =====================================================

if __name__ == "__main__":

    print("\nAI CUSTOMER INTELLIGENCE ASSISTANT")
    print("EVALUATION FRAMEWORK")

    print("\nSelect Evaluation Type:")
    print("1. Factual Accuracy Evaluation")
    print("2. Hallucination Evaluation")
    print("3. Conversational Memory Evaluation")
    print("4. Run All Evaluations")

    choice = input(
        "\nEnter your choice (1/2/3/4): "
    ).strip()

    if choice == "1":

        factual_results = run_evaluation()

        print_summary(
            factual_results,
            "FACTUAL ACCURACY EVALUATION SUMMARY"
        )

    elif choice == "2":

        hallucination_results = run_hallucination_evaluation()

        print_summary(
            hallucination_results,
            "HALLUCINATION EVALUATION SUMMARY"
        )

    elif choice == "3":

        conversation_results = run_conversation_evaluation()

        print_summary(
            conversation_results,
            "CONVERSATIONAL MEMORY EVALUATION SUMMARY"
        )

    elif choice == "4":

        factual_results = run_evaluation()

        hallucination_results = run_hallucination_evaluation()

        conversation_results = run_conversation_evaluation()

        print_summary(
            factual_results,
            "FACTUAL ACCURACY EVALUATION SUMMARY"
        )

        print_summary(
            hallucination_results,
            "HALLUCINATION EVALUATION SUMMARY"
        )

        print_summary(
            conversation_results,
            "CONVERSATIONAL MEMORY EVALUATION SUMMARY"
        )

        all_results = (
            factual_results
            + hallucination_results
            + conversation_results
        )

        print_summary(
            all_results,
            "OVERALL AI EVALUATION SUMMARY"
        )

    else:

        print("Invalid choice. Please run the script again.")