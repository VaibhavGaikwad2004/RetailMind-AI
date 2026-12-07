
import json
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]

SNAPSHOT_PATH = (
    PROJECT_ROOT
    / "data"
    / "deployment"
    / "analytics_snapshot.json"
)


class RetailAnalytics:

    def __init__(self):

        if not SNAPSHOT_PATH.is_file():
            raise FileNotFoundError(
                f"Analytics snapshot not found: {SNAPSHOT_PATH}"
            )

        with SNAPSHOT_PATH.open(
            "r",
            encoding="utf-8"
        ) as file:
            self.data = json.load(file)

    def business_overview(self):

        return self.data["business_overview"]

    def country_performance(self, top_n=10):

        result = pd.DataFrame(
            self.data["countries"]
        )

        return (
            result
            .head(top_n)
            .set_index("country")
        )

    def top_products(self, top_n=10):

        result = pd.DataFrame(
            self.data["top_products"]
        )

        return (
            result
            .head(top_n)
            .set_index(["stock_code", "description"])
        )

    def top_customers(self, top_n=10):

        result = pd.DataFrame(
            self.data["top_customers"]
        )

        return (
            result
            .head(top_n)
            .set_index("customer_id")
        )

    def customer_segment_performance(self):

        result = pd.DataFrame(
            self.data["customer_segments"]
        )

        return result.set_index("customer_segment")
