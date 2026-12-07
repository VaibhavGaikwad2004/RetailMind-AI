
from src.retailmind.rag.rag_pipeline import RAGPipeline

rag = RAGPipeline()


# Test 1: Ingest document
print("\n========== DOCUMENT INGESTION ==========")

ingestion_result = rag.ingest_document(
    "data/knowledge_base/retail_policy.txt"
)

print(ingestion_result)


# Test 2: Ask knowledge-based questions
questions = [
    "What are At-Risk Valuable Customers?",
    "How does RetailMind calculate inventory replenishment?",
    "What forecasting models does RetailMind use?",
    "Does merchandise sales value represent profit?",
    "What is the company's employee leave policy?"
]

for question in questions:

    print("\n" + "=" * 65)
    print("QUESTION:", question)
    print("=" * 65)

    result = rag.ask(question)

    print("\nANSWER:")
    print(result["answer"] if isinstance(result, dict) else result)

    if isinstance(result, dict):
        print("\nSOURCES:", result["sources"])
        print("RETRIEVED CHUNKS:", result["retrieved_chunks"])
