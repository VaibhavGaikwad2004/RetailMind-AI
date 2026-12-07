
from src.retailmind.genai.analytics_engine import RetailAnalytics


class AnalyticsRouter:

    def __init__(self):
        self.analytics = RetailAnalytics()

    def route(self, question: str):

        question = question.lower().strip()

        if not question:
            return {
                "intent": "unknown",
                "data": None
            }



        # Route conceptual and explanatory questions to the knowledge agent.
        conceptual_phrases = [
            "how does",
            "how do",
            "explain",
            "what is the process",
            "how is calculated",
            "how are calculated",
            "methodology behind",
            "methodology",
            "principle behind",
            "why does",
            "why do",
        ]

        if any(phrase in question for phrase in conceptual_phrases):
            return {
                "intent": "knowledge_base",
                "data": None
            }

        # Forecasting performance and demand prediction
        forecasting_keywords = [
            "forecast",
            "forecasting",
            "demand prediction",
            "model accuracy",
            "forecast accuracy",
            "wape",
            "mae",
            "rmse",
            "forecast model",
        ]

        if any(word in question for word in forecasting_keywords):
            return {
                "intent": "forecasting_performance",
                "data": None
            }

        # Inventory and procurement intelligence
        inventory_keywords = [
            "inventory",
            "stock level",
            "stock levels",
            "stockout",
            "reorder",
            "replenishment",
            "safety stock",
            "supplier lead time",
            "procurement",
            "stock coverage",
        ]

        if any(word in question for word in inventory_keywords):
            return {
                "intent": "inventory_status",
                "data": None
            }

        # Knowledge-base questions must be identified first.
        knowledge_topics = [
            "at-risk valuable customers",
            "high-value loyal customers",
            "recent developing customers",
            "inactive low-value customers",
            "inventory replenishment",
            "safety stock",
            "supplier lead time",
            "stock coverage",
            "critical inventory risk",
            "forecasting models",
            "arima",
            "sarima",
            "merchandise sales value",
            "employee leave policy"
        ]

        if any(topic in question for topic in knowledge_topics):
            return {
                "intent": "knowledge_base",
                "data": None
            }


        # Business overview
        if any(word in question for word in [
            "business overview",
            "business performance",
            "business revenue",
            "overall sales",
            "total sales",
            "total revenue",
            "total business revenue",
            "overall revenue",
            "sales summary",
            "how is the business",
            "business summary"
        ]):
            return {
                "intent": "business_overview",
                "data": self.analytics.business_overview()
            }

        # Country performance
        if any(word in question for word in [
            "country",
            "countries",
            "market",
            "geography",
            "geographical"
        ]):
            return {
                "intent": "country_performance",
                "data": self.analytics.country_performance(10)
            }

        # Customer segments
        if any(word in question for word in [
            "segment",
            "segments",
            "loyal customers",
            "at-risk customers",
            "inactive customers",
            "customer groups"
        ]):
            return {
                "intent": "customer_segments",
                "data": self.analytics.customer_segment_performance()
            }

        # Product performance
        if any(word in question for word in [
            "product",
            "products",
            "item",
            "items",
            "best selling",
            "top selling"
        ]):
            return {
                "intent": "top_products",
                "data": self.analytics.top_products(10)
            }

        # Customer performance
        if any(word in question for word in [
            "customer",
            "customers",
            "highest spending",
            "top buyers",
            "best customers"
        ]):
            return {
                "intent": "top_customers",
                "data": self.analytics.top_customers(10)
            }

        return {
            "intent": "unknown",
            "data": None
        }
