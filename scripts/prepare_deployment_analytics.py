
import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

TRANSACTIONS_PATH = (
    ROOT / "data" / "processed"
    / "retail_transactions_deduplicated.parquet"
)

SEGMENTS_PATH = (
    ROOT / "data" / "processed"
    / "customer_segments.parquet"
)

OUTPUT_PATH = (
    ROOT / "data" / "deployment"
    / "analytics_snapshot.json"
)

EXCLUDED_DESCRIPTIONS = {
    "MANUAL",
    "AMAZON FEE",
    "ADJUST BAD DEBT",
    "POSTAGE",
    "DOTCOM POSTAGE",
    "CARRIAGE",
    "NEXT DAY CARRIAGE",
    "BANK CHARGES",
}


def records(dataframe):
    return json.loads(
        dataframe.reset_index().to_json(
            orient="records"
        )
    )


def main():

    print("Loading transaction dataset...")

    df = pd.read_parquet(TRANSACTIONS_PATH)

    descriptions = (
        df["description"]
        .fillna("")
        .str.strip()
        .str.upper()
    )

    df = df[
        ~descriptions.isin(EXCLUDED_DESCRIPTIONS)
    ].copy()

    print("Calculating business overview...")

    overview = {
        "total_merchandise_sales": round(
            float(df["revenue"].sum()), 2
        ),
        "unique_invoices": int(
            df["invoice_id"].nunique()
        ),
        "unique_products": int(
            df["stock_code"].nunique()
        ),
        "unique_customers": int(
            df["customer_id"].nunique()
        ),
        "countries": int(
            df["country"].nunique()
        ),
    }

    print("Calculating country performance...")

    countries = (
        df.groupby("country")
        .agg(
            revenue=("revenue", "sum"),
            orders=("invoice_id", "nunique"),
            quantity_sold=("quantity", "sum"),
            customers=("customer_id", "nunique"),
        )
        .sort_values("revenue", ascending=False)
        .round(2)
        .head(50)
    )

    print("Calculating top products...")

    products = (
        df.groupby(["stock_code", "description"])
        .agg(
            revenue=("revenue", "sum"),
            quantity_sold=("quantity", "sum"),
            orders=("invoice_id", "nunique"),
        )
        .sort_values("revenue", ascending=False)
        .round(2)
        .head(50)
    )

    print("Calculating top customers...")

    customer_df = df.dropna(
        subset=["customer_id"]
    )

    customers = (
        customer_df.groupby("customer_id")
        .agg(
            revenue=("revenue", "sum"),
            orders=("invoice_id", "nunique"),
        )
        .sort_values("revenue", ascending=False)
        .round(2)
        .head(50)
    )

    del df, customer_df

    print("Calculating customer segments...")

    segments_df = pd.read_parquet(SEGMENTS_PATH)

    segments = (
        segments_df.groupby("customer_segment")
        .agg(
            customers=("customer_id", "nunique"),
            revenue=("monetary", "sum"),
            average_customer_value=("monetary", "mean"),
        )
        .sort_values("revenue", ascending=False)
        .round(2)
    )

    snapshot = {
        "business_overview": overview,
        "countries": records(countries),
        "top_products": records(products),
        "top_customers": records(customers),
        "customer_segments": records(segments),
    }

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with OUTPUT_PATH.open("w", encoding="utf-8") as file:
        json.dump(snapshot, file, indent=2)

    print("\nAnalytics snapshot generated successfully.")
    print(f"Output: {OUTPUT_PATH}")
    print(f"Countries: {len(countries)}")
    print(f"Products: {len(products)}")
    print(f"Customers: {len(customers)}")
    print(f"Segments: {len(segments)}")


if __name__ == "__main__":
    main()
