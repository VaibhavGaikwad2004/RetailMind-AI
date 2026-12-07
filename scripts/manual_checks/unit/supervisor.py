
from src.retailmind.agents.supervisor import RetailMindSupervisor


supervisor = RetailMindSupervisor()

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

print("\n========== RETAILMIND SUPERVISOR TEST ==========")

for question in test_questions:

    state = {
        "question": question
    }

    result = supervisor.route(state)

    print("\nQuestion:", question)
    print("Detected intent:", result["intent"])
    print("Selected agent:", result["agent_name"])

print("\n========== SUPERVISOR TEST COMPLETED ==========")
