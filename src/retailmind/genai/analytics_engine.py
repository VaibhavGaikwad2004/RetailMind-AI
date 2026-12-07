
from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "retail_transactions_deduplicated.parquet"
)


class RetailAnalytics:

    def __init__(self):
        self.df = pd.read_parquet(DATA_PATH)

        # Remove operational charges, matching the earlier EDA.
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

        self.df = self.df[
            ~self.df["description"]
            .str.strip()
            .str.upper()
            .isin(operational_descriptions)
        ].copy()

    def business_overview(self):
        return {
            "total_merchandise_sales": float(
                round(self.df["revenue"].sum(), 2)
            ),
            "unique_invoices": int(
                self.df["invoice_id"].nunique()
            ),
            "unique_products": int(
                self.df["stock_code"].nunique()
            ),
            "unique_customers": int(
                self.df["customer_id"].nunique()
            ),
            "countries": int(
                self.df["country"].nunique()
            ),
        }

    def country_performance(self, top_n=10):
        result = (
            self.df.groupby("country")
            .agg(
                revenue=("revenue", "sum"),
                orders=("invoice_id", "nunique"),
                quantity_sold=("quantity", "sum"),
                customers=("customer_id", "nunique"),
            )
            .sort_values("revenue", ascending=False)
            .head(top_n)
            .round(2)
        )

        return result

    def top_products(self, top_n=10):
        result = (
            self.df.groupby(["stock_code", "description"])
            .agg(
                revenue=("revenue", "sum"),
                quantity_sold=("quantity", "sum"),
                orders=("invoice_id", "nunique"),
            )
            .sort_values("revenue", ascending=False)
            .head(top_n)
            .round(2)
        )

        return result

    def top_customers(self, top_n=10):
        customer_df = self.df.dropna(
            subset=["customer_id"]
        )

        result = (
            customer_df.groupby("customer_id")
            .agg(
                revenue=("revenue", "sum"),
                orders=("invoice_id", "nunique"),
            )
            .sort_values("revenue", ascending=False)
            .head(top_n)
            .round(2)
        )

        return result

    def customer_segment_performance(self):
        segment_path = (
            PROJECT_ROOT
            / "data"
            / "processed"
            / "customer_segments.parquet"
        )

        segments = pd.read_parquet(segment_path)

        result = (
            segments.groupby("customer_segment")
            .agg(
                customers=("customer_id", "nunique"),
                revenue=("monetary", "sum"),
                average_customer_value=("monetary", "mean"),
            )
            .sort_values("revenue", ascending=False)
            .round(2)
        )

        return result
