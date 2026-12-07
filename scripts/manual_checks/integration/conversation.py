
from src.retailmind.genai.conversation import RetailConversation

chat = RetailConversation()

questions = [
    "Which products have critical inventory risk?",
    "What is their combined replenishment cost?",
    "Which of these products has higher daily forecast demand?"
]

for question in questions:

    print("\nUSER:", question)

    answer = chat.ask(question)

    print("\nRETAILMIND:", answer)
    print("\n" + "=" * 70)
