
from src.retailmind.genai.query_router import AnalyticsRouter

router = AnalyticsRouter()

questions = [
    "Give me a business overview",
    "Which country generates the highest sales?",
    "Show me the top 5 products",
    "Who are our highest spending customers?",
    "Explain our customer segments",
    "What is the weather today?"
]

for question in questions:

    print("\nQUESTION:", question)

    result = router.route(question)

    print("INTENT:", result["intent"])
    print("DATA:")
    print(result["data"])
