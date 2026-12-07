
from src.retailmind.agents.forecasting_agent import ForecastingAgent

agent = ForecastingAgent()

questions = [
    "Which forecasting models perform best?",
    "What is the WAPE of product 22423?",
    "Show forecasting performance for product 85123A.",
    "What model was selected for product 47566?",
]

print("\n========== FORECASTING AGENT TEST ==========")

for question in questions:

    print("\n" + "=" * 65)
    print("QUESTION:", question)
    print("=" * 65)

    print(agent.answer(question))

print("\n========== TEST COMPLETED ==========")
