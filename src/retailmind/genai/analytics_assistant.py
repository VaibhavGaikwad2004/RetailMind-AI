
import json

from src.retailmind.genai.query_router import AnalyticsRouter
from src.retailmind.genai.groq_client import ask_groq
from src.retailmind.rag.rag_pipeline import RAGPipeline


SYSTEM_PROMPT = """
You are RetailMind AI, an intelligent retail business analyst.

Your task is to explain business analytics results clearly.

STRICT RULES:
1. Use only the data provided in the analytics results.
2. Never invent revenue, orders, customers, or product figures.
3. Do not perform calculations when the exact result is not provided.
4. Clearly distinguish sales value from profit.
5. Use GBP (£) for monetary values.
6. Explain important business insights in simple language.
7. If the data is insufficient, say so.
8. Mention unusual observations when relevant.
9. Do not claim historical data represents current business conditions.
10. Never claim that revenue, spending, or customer activity
    is increasing or decreasing over time unless time-series
    comparison data is explicitly provided.
11. Do not describe a segment as newly acquired unless
    acquisition dates or first-purchase data support it.
12. Distinguish observed facts from business recommendations.
13. Refer to total_merchandise_sales only as
    "total merchandise sales value", not verified net revenue.

14. Do not infer customer purchasing behavior, wholesale activity,
    or reasons behind product performance from aggregate figures.

15. Do not report customer counts, average spending, or other
    derived metrics unless explicitly provided in analytics results.

16. If a question asks for a metric that is absent from the
    analytics results, clearly state that the metric is unavailable.
17. If asked for total business revenue, state that verified
    overall business revenue is unavailable. Report the
    available total merchandise sales value of £19,654,807.53
    when that exact value is supplied in analytics results.
    Never call it an estimate of revenue, net revenue, or profit.

18. For unusual product observations, report only the exact
    supplied quantity and order count. Do not speculate about
    bulk purchases, wholesale activity, large customers,
    data anomalies, or possible causes.

19. Do not calculate ratios, percentages, rankings comparisons,
    averages, or other derived figures unless those exact results
    are explicitly provided in the analytics results.

20. The dataset covers historical transactions from 2009 to 2011.
    Never describe its results as current business performance.
"""




class AnalyticsAssistant:

    def __init__(self):

        self.router = AnalyticsRouter()
        self.rag = RAGPipeline()

        if self.rag.vector_store.get_document_count() == 0:
            self.rag.ingest_document(
                "data/knowledge_base/retail_policy.txt"
            )

    @staticmethod
    def format_currency(value):
        return f"£{float(value):,.2f}"

    @staticmethod
    def format_number(value):
        return f"{int(value):,}"

    @staticmethod
    def historical_note():
        return (
            "\n\nAll figures represent historical transactions "
            "from 2009 to 2011, not current business performance."
        )

    @staticmethod
    def format_business_overview(data):

        return "\n".join([
            "## Retail Business Overview",
            "",
            f"- **Total merchandise sales value:** "
            f"{AnalyticsAssistant.format_currency(data['total_merchandise_sales'])}",
            f"- **Unique invoices:** "
            f"{AnalyticsAssistant.format_number(data['unique_invoices'])}",
            f"- **Unique products:** "
            f"{AnalyticsAssistant.format_number(data['unique_products'])}",
            f"- **Identified customers:** "
            f"{AnalyticsAssistant.format_number(data['unique_customers'])}",
            f"- **Countries:** "
            f"{AnalyticsAssistant.format_number(data['countries'])}",
            "",
            "Note: Merchandise sales value is not verified "
            "net revenue or profit."
        ]) + AnalyticsAssistant.historical_note()

    @staticmethod
    def format_country_performance(data):

        if data is None or data.empty:
            return "No country performance data is available."

        df = data.reset_index()

        lines = [
            "## Country Sales Performance",
            "",
            "| Rank | Country | Merchandise sales value (£) | Orders | Quantity sold | Customers |",
            "|---:|---|---:|---:|---:|---:|"
        ]

        for rank, row in enumerate(
            df.to_dict(orient="records"), start=1
        ):

            lines.append(
                f"| {rank} "
                f"| {row['country']} "
                f"| {AnalyticsAssistant.format_currency(row['revenue'])} "
                f"| {AnalyticsAssistant.format_number(row['orders'])} "
                f"| {AnalyticsAssistant.format_number(row['quantity_sold'])} "
                f"| {AnalyticsAssistant.format_number(row['customers'])} |"
            )

        return "\n".join(lines) + AnalyticsAssistant.historical_note()


    @staticmethod
    def format_top_products(data):

        if data is None or data.empty:
            return "No product analytics data is available."

        df = data.reset_index()

        lines = [
            "## Top-selling Products",
            "",
            "| Rank | Stock code | Description | Sales value (£) | Quantity sold | Orders |",
            "|---:|---|---|---:|---:|---:|"
        ]

        for rank, row in enumerate(
            df.to_dict(orient="records"), start=1
        ):

            lines.append(
                f"| {rank} "
                f"| {row['stock_code']} "
                f"| {row['description']} "
                f"| {AnalyticsAssistant.format_currency(row['revenue'])} "
                f"| {AnalyticsAssistant.format_number(row['quantity_sold'])} "
                f"| {AnalyticsAssistant.format_number(row['orders'])} |"
            )

        # Include the unusual observation only when verified
        # against the actual returned analytics data.
        unusual_product = df[
            df["stock_code"].astype(str).str.strip() == "23843"
        ]

        if not unusual_product.empty:

            row = unusual_product.iloc[0]

            if (
                int(row["quantity_sold"]) == 80995
                and int(row["orders"]) == 1
            ):

                lines.extend([
                    "",
                    "### Data observation",
                    "",
                    f"Product {row['stock_code']} "
                    f"({row['description']}) recorded "
                    f"{AnalyticsAssistant.format_number(row['quantity_sold'])} "
                    f"units sold across "
                    f"{AnalyticsAssistant.format_number(row['orders'])} order.",
                    "",
                    "The available analytics do not establish the cause "
                    "of this observation."
                ])

        return "\n".join(lines) + AnalyticsAssistant.historical_note()

    @staticmethod
    def format_top_customers(data):

        if data is None or data.empty:
            return "No customer analytics data is available."

        df = data.reset_index()

        lines = [
            "## Highest-spending Identified Customers",
            "",
            "| Rank | Customer ID | Merchandise sales value (£) | Orders |",
            "|---:|---:|---:|---:|"
        ]

        for rank, row in enumerate(
            df.to_dict(orient="records"), start=1
        ):

            lines.append(
                f"| {rank} "
                f"| {row['customer_id']} "
                f"| {AnalyticsAssistant.format_currency(row['revenue'])} "
                f"| {AnalyticsAssistant.format_number(row['orders'])} |"
            )

        return "\n".join(lines) + AnalyticsAssistant.historical_note()

    @staticmethod
    def format_customer_segments(data):

        if data is None or data.empty:
            return "No customer segment data is available."

        df = data.reset_index()

        lines = [
            "## Customer Segment Performance",
            "",
            "| Customer segment | Customers | Merchandise sales value (£) | Average customer monetary value (£) |",
            "|---|---:|---:|---:|"
        ]

        for row in df.to_dict(orient="records"):

            lines.append(
                f"| {row['customer_segment']} "
                f"| {AnalyticsAssistant.format_number(row['customers'])} "
                f"| {AnalyticsAssistant.format_currency(row['revenue'])} "
                f"| {AnalyticsAssistant.format_currency(row['average_customer_value'])} |"
            )

        return "\n".join(lines) + AnalyticsAssistant.historical_note()

    def ask(self, question: str) -> str:

        if not question or not question.strip():
            return "Please enter a valid business question."

        result = self.router.route(question)

        # Knowledge-base and unknown questions use RAG.
        if result["intent"] in ["knowledge_base", "unknown"]:

            rag_result = self.rag.ask(question)

            if isinstance(rag_result, dict):
                return rag_result["answer"]

            return rag_result

        # Deterministic structured analytics responses.
        formatters = {
            "business_overview": self.format_business_overview,
            "country_performance": self.format_country_performance,
            "top_products": self.format_top_products,
            "top_customers": self.format_top_customers,
            "customer_segments": self.format_customer_segments,
        }

        intent = result["intent"]

        if intent in formatters:
            return formatters[intent](result["data"])

        return "This analytics intent is not yet supported."
