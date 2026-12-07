
from src.retailmind.agents.supervisor import RetailMindSupervisor

supervisor = RetailMindSupervisor()

tests = {
    "How does inventory replenishment work?": "knowledge_agent",
    "Which products need reordering?": "inventory_agent",
    "What is our critical inventory risk?": "inventory_agent",
    "Explain the forecasting methodology": "knowledge_agent",
    "Which forecasting models perform best?": "forecasting_agent",
    "What is the WAPE of product 22423?": "forecasting_agent",
    "How does RFM segmentation work?": "knowledge_agent",
    "Show customer segment performance": "customer_agent",
    "What is our total business revenue?": "analytics_agent",
}

print("\n========== ROUTING REGRESSION TEST ==========")

passed = 0

for question, expected_agent in tests.items():

    result = supervisor.route({"question": question})
    actual_agent = result["agent_name"]

    status = "PASS" if actual_agent == expected_agent else "FAIL"

    print(f"\n[{status}] {question}")
    print("Expected:", expected_agent)
    print("Actual:", actual_agent)

    if status == "PASS":
        passed += 1

print(f"\nResults: {passed}/{len(tests)} passed")

assert passed == len(tests), "Routing regression test failed!"

print("\nAll routing tests passed!")
