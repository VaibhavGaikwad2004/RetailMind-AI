
from src.retailmind.genai.analytics_assistant import AnalyticsAssistant

assistant = AnalyticsAssistant()

test_questions = [
    "What is our total business revenue?",
    "Which countries generate the highest sales?",
    "What are our top-selling products?",
    "Who are our highest spending customers?",
    "What are At-Risk Valuable Customers?",
    "Show customer segment performance.",
    "How does inventory replenishment work?",
    "Which forecasting models does RetailMind use?",
    "Does merchandise sales value represent profit?",
    "What is the company's employee leave policy?"
]

print("\n========== RETAILMIND UNIFIED ASSISTANT ==========")

for question in test_questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    answer = assistant.ask(question)

    print("\nRETAILMIND RESPONSE:")
    print(answer)

print("\n========== INTEGRATION TEST COMPLETED ==========")
