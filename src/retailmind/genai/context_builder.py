
from pathlib import Path

import pandas as pd


# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
SYNTHETIC_DIR = PROJECT_ROOT / "data" / "synthetic"
FORECAST_REPORT_DIR = PROJECT_ROOT / "reports" / "forecasting"


def build_retail_context() -> str:
    """
    Load RetailMind's saved analytical outputs
    and convert them into context for the LLM.
    """

    # 1. Load business transactions
    transactions = pd.read_parquet(
        PROCESSED_DIR / "retail_transactions_deduplicated.parquet"
    )

    operational_descriptions = [
        "MANUAL",
        "AMAZON FEE",
        "ADJUST BAD DEBT",
        "POSTAGE",
        "DOTCOM POSTAGE",
        "CARRIAGE",
        "NEXT DAY CARRIAGE",
        "BANK CHARGES",
    ]

    transactions = transactions[
        ~transactions["description"]
        .str.strip()
        .str.upper()
        .isin(operational_descriptions)
    ].copy()

    # 2. Calculate business metrics
    business_metrics = {
        "Total merchandise sales value": transactions["revenue"].sum(),
        "Unique invoices": transactions["invoice_id"].nunique(),
        "Unique products": transactions["stock_code"].nunique(),
        "Unique identified customers": transactions["customer_id"].nunique(),
        "Countries": transactions["country"].nunique(),
        "Transaction rows": len(transactions),
    }

    # 3. Load customer segments
    customer_segments = pd.read_parquet(
        PROCESSED_DIR / "customer_segments.parquet"
    )

    segment_summary = (
        customer_segments.groupby("customer_segment")
        .agg(
            customers=("customer_id", "nunique"),
            average_recency=("recency", "mean"),
            average_frequency=("frequency", "mean"),
            average_monetary=("monetary", "mean"),
            total_revenue=("monetary", "sum"),
        )
        .round(2)
    )

    # 4. Load inventory recommendations
    inventory = pd.read_csv(
        PROCESSED_DIR / "forecast_based_inventory_recommendations.csv"
    )

    # 5. Load inventory risk assessment
    inventory_risk = pd.read_csv(
        FORECAST_REPORT_DIR / "inventory_risk_assessment.csv"
    )

    # 6. Load model leaderboard
    model_leaderboard = pd.read_csv(
        FORECAST_REPORT_DIR / "validated_model_leaderboard.csv"
    )

    # 7. Load synthetic inventory data
    inventory_data = pd.read_csv(
        SYNTHETIC_DIR / "inventory_data.csv"
    )

    # Build readable context
    context = f"""
RETAILMIND AI - BUSINESS INTELLIGENCE CONTEXT

IMPORTANT DATA LIMITATION:
The transaction dataset covers December 2009 to December 2011.
Inventory values are synthetic demonstration data.
Forecasts are historical-model extrapolations, not live demand.

1. BUSINESS OVERVIEW

"""

    for metric, value in business_metrics.items():
        if "sales value" in metric:
            context += f"{metric}: £{value:,.2f}\n"
        else:
            context += f"{metric}: {value:,}\n"

    context += "\n2. CUSTOMER SEGMENTATION\n"
    context += segment_summary.to_string()

    context += "\n\n3. INVENTORY RECOMMENDATIONS\n"
    context += inventory.to_string(index=False)

    context += "\n\n4. INVENTORY RISK ASSESSMENT\n"
    context += inventory_risk.to_string(index=False)

    context += "\n\n5. DEMAND FORECAST MODEL LEADERBOARD\n"
    context += model_leaderboard.to_string(index=False)

    context += "\n\n6. SYNTHETIC INVENTORY INPUTS\n"
    context += inventory_data.to_string(index=False)

    context += """

INSTRUCTIONS:
- Answer using the supplied business data.
- Do not invent figures or assume missing information.
- Clearly distinguish historical transaction data from synthetic inventory data.
- Explain calculations and business implications where useful.
- If the requested information is unavailable, say so.
- Treat all forecasts as historical demonstrations, not current predictions.
"""

    return context
