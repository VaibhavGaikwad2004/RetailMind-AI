
from src.retailmind.rag.rag_pipeline import RAGPipeline

rag = RAGPipeline()

test_questions = {
    "KNOWN": [
        "What are At-Risk Valuable Customers?",
        "How is inventory replenishment calculated?",
        "Which forecasting models are used?",
        "Does merchandise sales value mean profit?"
    ],
    "UNKNOWN": [
        "What is the employee leave policy?",
        "Who is the company's CEO?",
        "What is the company's office address?",
        "How many employees work in the company?"
    ]
}

for category, questions in test_questions.items():

    print("\n" + "=" * 70)
    print(f"{category} QUESTIONS")
    print("=" * 70)

    for question in questions:

        results = rag.retrieve(question, top_k=3)

        print(f"\nQuestion: {question}")

        for i, result in enumerate(results, start=1):
            print(
                f"  Result {i} | "
                f"Distance: {result['distance']:.4f} | "
                f"Source: {result['metadata']['source']}"
            )
