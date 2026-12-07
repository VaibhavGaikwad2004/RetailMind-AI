
from src.retailmind.rag.rag_pipeline import RAGPipeline

rag = RAGPipeline()

rag.ingest_document("data/knowledge_base/retail_policy.txt")

# Each expected phrase represents an important fact
# that should appear in the generated answer.
test_cases = [
    {
        "question": "What are At-Risk Valuable Customers?",
        "expected": [
            "significant sales",
            "recently"
        ]
    },
    {
        "question": "How does RetailMind calculate inventory replenishment?",
        "expected": [
            "forecast",
            "supplier lead time",
            "safety stock",
            "stock coverage"
        ]
    },
    {
        "question": "What forecasting models does RetailMind use?",
        "expected": [
            "arima",
            "sarima",
            "baseline"
        ]
    },
    {
        "question": "Does merchandise sales value represent profit?",
        "expected": [
            "profit",
            "not"
        ]
    }
]

print("\n========== ANSWER QUALITY EVALUATION ==========")

passed = 0

for test in test_cases:

    result = rag.ask(test["question"])

    answer = result["answer"].lower()

    missing = [
        phrase for phrase in test["expected"]
        if phrase not in answer
    ]

    success = (
        result["retrieval_status"] == "relevant_context_found"
        and len(result["sources"]) > 0
        and len(missing) == 0
    )

    if success:
        passed += 1

    print("\nQuestion:", test["question"])
    print("Answer:", result["answer"])
    print("Missing expected facts:", missing)
    print("Result:", "PASS" if success else "FAIL")


print("\n========== FINAL SUMMARY ==========")

print(f"Answers passed: {passed}/{len(test_cases)}")

print(
    f"Answer quality check rate: "
    f"{passed / len(test_cases) * 100:.2f}%"
)

assert passed == len(test_cases), (
    "Some generated answers failed the expected-fact checks."
)

# Test unsupported questions.
print("\n========== UNKNOWN QUESTION TEST ==========")

unknown_result = rag.ask(
    "What is the company's employee leave policy?"
)

print("Answer:", unknown_result["answer"])
print("Retrieval status:", unknown_result["retrieval_status"])

assert (
    unknown_result["retrieval_status"] == "insufficient_relevance"
), "Unknown question was not rejected."

print("\nSUCCESS: All answer quality checks passed!")
