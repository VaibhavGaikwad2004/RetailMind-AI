
from src.retailmind.genai.query_router import AnalyticsRouter


class RetailMindSupervisor:

    def __init__(self, analytics=None):
        self.router = AnalyticsRouter(analytics=analytics)

    def route(self, state: dict) -> dict:
        """
        Identify the user's intent and select an agent.
        """

        question = state.get("question", "").strip()

        if not question:
            return {
                "intent": "unknown",
                "agent_name": "none",
                "error": "Please enter a valid business question.",
            }

        result = self.router.route(question)

        intent = result["intent"]

        # Map detected intents to specialized agents.
        agent_mapping = {
            "business_overview": "analytics_agent",
            "country_performance": "analytics_agent",
            "top_products": "analytics_agent",

            "top_customers": "customer_agent",
            "customer_segments": "customer_agent",

            "forecasting_performance": "forecasting_agent",
            "inventory_status": "inventory_agent",

            "knowledge_base": "knowledge_agent",
            "unknown": "knowledge_agent",
        }

        return {
            "intent": intent,
            "analytics_data": result.get("data"),
            "agent_name": agent_mapping.get(
                intent, "knowledge_agent"
            ),
        }