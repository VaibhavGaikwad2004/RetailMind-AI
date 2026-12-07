
from src.retailmind.agents.inventory_agent import InventoryAgent

agent = InventoryAgent()

questions = [
    "Show inventory overview.",
    "Which products have critical inventory risk?",
    "Which products need reordering?",
    "Show inventory details for product 85123A.",
    "What is the recommended order quantity for 22423?",
]

print("\n========== INVENTORY AGENT TEST ==========")

for question in questions:

    print("\n" + "=" * 65)
    print("QUESTION:", question)
    print("=" * 65)

    print(agent.answer(question))

print("\n========== TEST COMPLETED ==========")
