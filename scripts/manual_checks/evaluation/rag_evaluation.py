
from src.retailmind.rag.rag_pipeline import (
    RAGPipeline,
    MAX_RETRIEVAL_DISTANCE
)

rag = RAGPipeline()

# Ensure the knowledge base contains the latest document.
rag.ingest_document("data/knowledge_base/retail_policy.txt")


known_questions = [
    "What are At-Risk Valuable Customers?",
    "How is inventory replenishment calculated?",
    "Which forecasting models are used?",
    "Does merchandise sales value mean profit?"
]

unknown_questions = [
    "What is the employee leave policy?",
    "Who is the company's CEO?",
    "What is the company's office address?",
    "How many employees work in the company?"
]


print("\n========== RAG RETRIEVAL EVALUATION ==========")

known_passed = 0
unknown_passed = 0

# Evaluate known questions.
print("\nKNOWN QUESTIONS")

for question in known_questions:

    results = rag.retrieve(question, top_k=3)

    best_distance = results[0]["distance"] if results else float("inf")

    passed = best_distance <= MAX_RETRIEVAL_DISTANCE

    if passed:
        known_passed += 1

    print(f"\nQuestion: {question}")
    print(f"Best distance: {best_distance:.4f}")
    print(f"Expected: Relevant")
    print(f"Result: {'PASS' if passed else 'FAIL'}")


# Evaluate unknown questions.
print("\nUNKNOWN QUESTIONS")

for question in unknown_questions:

    results = rag.retrieve(question, top_k=3)

    best_distance = results[0]["distance"] if results else float("inf")

    rejected = best_distance > MAX_RETRIEVAL_DISTANCE

    if rejected:
        unknown_passed += 1

    print(f"\nQuestion: {question}")
    print(f"Best distance: {best_distance:.4f}")
    print(f"Expected: Rejected")
    print(f"Result: {'PASS' if rejected else 'FAIL'}")


# Calculate evaluation metrics.
known_recall = known_passed / len(known_questions) * 100
unknown_rejection_rate = unknown_passed / len(unknown_questions) * 100

print("\n========== EVALUATION SUMMARY ==========")

print(f"Known questions passed: {known_passed}/{len(known_questions)}")
print(f"Known-question retrieval rate: {known_recall:.2f}%")

print(
    f"Unknown questions rejected: "
    f"{unknown_passed}/{len(unknown_questions)}"
)

print(
    f"Unknown-question rejection rate: "
    f"{unknown_rejection_rate:.2f}%"
)

print(f"Relevance threshold: {MAX_RETRIEVAL_DISTANCE}")

# Automated validation.
assert known_passed == len(known_questions), (
    "Some known questions failed retrieval."
)

assert unknown_passed == len(unknown_questions), (
    "Some unknown questions were not rejected."
)

print("\nSUCCESS: All RAG retrieval evaluation checks passed!")
