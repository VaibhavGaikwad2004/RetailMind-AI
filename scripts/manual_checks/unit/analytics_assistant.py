
from src.retailmind.genai.analytics_assistant import AnalyticsAssistant

assistant = AnalyticsAssistant()

questions = [
    "Give me a business overview",
    "Which country generates the highest sales?",
    "Show me the top 5 products",
    "Who are our highest spending customers?",
    "Explain our customer segments",
    "What is the weather today?"
]

for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    answer = assistant.ask(question)

    print("\nRETAILMIND AI:")
    print(answer)
