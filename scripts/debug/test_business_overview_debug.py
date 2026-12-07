
from src.retailmind.genai.query_router import AnalyticsRouter
import json

router = AnalyticsRouter()

result = router.route("What is our total business revenue?")

print("\n========== ROUTER DEBUG ==========")

print("Detected intent:")
print(result["intent"])

print("\nRaw analytics data:")
print(result["data"])

print("\nJSON serialized analytics data:")
print(json.dumps(result["data"], indent=2, default=str))

print("\n========== END DEBUG ==========")
