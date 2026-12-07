
from src.retailmind.agents.supervisor import RetailMindSupervisor

supervisor = RetailMindSupervisor()

questions = [
    "Which forecasting models perform best?",
    "What is the WAPE of product 22423?",
    "Which products need reordering?",
    "What is our critical inventory risk?",
    "How does RFM segmentation work?",
    "What is our total business revenue?",
]

print("\n========== SPECIALIZED AGENT ROUTING ==========")

for question in questions:

    result = supervisor.route({
        "question": question
    })

    print("\nQuestion:", question)
    print("Intent:", result["intent"])
    print("Agent:", result["agent_name"])

print("\n========== ROUTING TEST COMPLETED ==========")
