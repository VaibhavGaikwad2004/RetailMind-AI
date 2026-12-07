from src.retailmind.genai.analytics_engine import RetailAnalytics


class AnalyticsRouter:

    def __init__(self, analytics=None):
        self.analytics = analytics or RetailAnalytics()

    def route(self, question: str):

        question = question.lower().strip()

        if not question:
            return {"intent": "unknown", "data": None}

        conceptual_phrases = [
            "how does", "how do", "explain",
            "what is the process", "how is calculated",
            "how are calculated", "methodology behind",
            "methodology", "principle behind", "why does", "why do"
        ]

        if any(p in question for p in conceptual_phrases):
            return {"intent": "knowledge_base", "data": None}

        if any(w in question for w in [
            "forecast", "forecasting", "demand prediction",
            "model accuracy", "forecast accuracy", "wape",
            "mae", "rmse", "forecast model"
        ]):
            return {"intent": "forecasting_performance", "data": None}

        if any(w in question for w in [
            "inventory", "stock level", "stock levels",
            "stockout", "reorder", "replenishment",
            "safety stock", "supplier lead time",
            "procurement", "stock coverage"
        ]):
            return {"intent": "inventory_status", "data": None}

        if any(t in question for t in [
            "at-risk valuable customers", "high-value loyal customers",
            "recent developing customers", "inactive low-value customers",
            "inventory replenishment", "safety stock",
            "supplier lead time", "stock coverage",
            "critical inventory risk", "forecasting models",
            "arima", "sarima", "merchandise sales value",
            "employee leave policy"
        ]):
            return {"intent": "knowledge_base", "data": None}

        if any(w in question for w in [
            "business overview", "business performance",
            "business revenue", "overall sales", "total sales",
            "total revenue", "total business revenue",
            "overall revenue", "sales summary",
            "how is the business", "business summary"
        ]):
            return {
                "intent": "business_overview",
                "data": self.analytics.business_overview()
            }

        if any(w in question for w in [
            "country", "countries", "market",
            "geography", "geographical"
        ]):
            return {
                "intent": "country_performance",
                "data": self.analytics.country_performance(10)
            }

        if any(w in question for w in [
            "segment", "segments", "loyal customers",
            "at-risk customers", "inactive customers",
            "customer groups"
        ]):
            return {
                "intent": "customer_segments",
                "data": self.analytics.customer_segment_performance()
            }

        if any(w in question for w in [
            "product", "products", "item", "items",
            "best selling", "top selling"
        ]):
            return {
                "intent": "top_products",
                "data": self.analytics.top_products(10)
            }

        if any(w in question for w in [
            "customer", "customers", "highest spending",
            "top buyers", "best customers"
        ]):
            return {
                "intent": "top_customers",
                "data": self.analytics.top_customers(10)
            }

        return {"intent": "unknown", "data": None}