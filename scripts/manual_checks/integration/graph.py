
from src.retailmind.agents.graph import RetailMindGraph

retailmind = RetailMindGraph()

test_questions = [
    "What is our total business revenue?",
    "Which countries generate the highest sales?",
    "What are our top-selling products?",
    "Who are our highest spending customers?",
    "Show customer segment performance.",
    "How does inventory replenishment work?",
    "Which forecasting models does RetailMind use?",
    "What is the company's employee leave policy?",
]

print("\n========== RETAILMIND LANGGRAPH TEST ==========")

for question in test_questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    response = retailmind.ask(question)

    print("\nRETAILMIND RESPONSE:")
    print(response)

print("\n========== LANGGRAPH TEST COMPLETED ==========")
