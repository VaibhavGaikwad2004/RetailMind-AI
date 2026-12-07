
from src.retailmind.agents.graph import RetailMindGraph

retailmind = RetailMindGraph()

questions = [
    "What is our total business revenue?",
    "Which countries generate the highest sales?",
    "Who are our highest spending customers?",
    "Show customer segment performance.",
    "Which forecasting models perform best?",
    "What is the WAPE of product 22423?",
    "Which products need reordering?",
    "What is our critical inventory risk?",
    "How does inventory replenishment work?",
    "What is the company's employee leave policy?",
]

print("\n========== RETAILMIND FIVE-AGENT SYSTEM ==========")

for question in questions:

    print("\n" + "=" * 75)
    print("QUESTION:", question)
    print("=" * 75)

    response = retailmind.ask(question)

    print("\nRETAILMIND RESPONSE:")
    print(response)

print("\n========== FIVE-AGENT TEST COMPLETED ==========")
