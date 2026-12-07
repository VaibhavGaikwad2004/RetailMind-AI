
from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/processed/retail_transactions.parquet")


def validate_dataset():
    print("Loading processed retail dataset...")

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}. "
            "Run profile_retail_data.py first."
        )

    df = pd.read_parquet(DATA_PATH)

    print("\n========== DATASET OVERVIEW ==========")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns)}")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")

    print("\n========== COLUMN NAMES ==========")
    print(df.columns.tolist())

    print("\n========== DATA TYPES ==========")
    print(df.dtypes)

    print("\n========== MISSING VALUES ==========")
    print(df.isnull().sum())

    print("\n========== VALIDATION CHECKS ==========")

    assert not df.empty, "Dataset is empty!"
    assert df["invoice_id"].notna().all(), "Missing invoice IDs!"
    assert df["stock_code"].notna().all(), "Missing stock codes!"
    assert df["invoice_datetime"].notna().all(), "Invalid invoice dates!"
    assert (df["quantity"] > 0).all(), "Non-positive quantities found!"
    assert (df["unit_price"] > 0).all(), "Non-positive prices found!"
    assert (df["revenue"] > 0).all(), "Non-positive revenue found!"

    cancellation_count = (
        df["invoice_id"].astype(str).str.startswith("C").sum()
    )
    assert cancellation_count == 0, "Cancellation invoices found!"

    print("PASS: Dataset is not empty")
    print("PASS: Required invoice and product IDs are present")
    print("PASS: Invoice dates are valid")
    print("PASS: Quantities are positive")
    print("PASS: Unit prices are positive")
    print("PASS: Revenue values are positive")
    print("PASS: Cancellation invoices are removed")

    print("\n========== SAMPLE DATA ==========")
    print(df.head())

    print("\n========== BUSINESS METRICS ==========")
    print(f"Total revenue: {df['revenue'].sum():,.2f}")
    print(f"Unique invoices: {df['invoice_id'].nunique():,}")
    print(f"Unique products: {df['stock_code'].nunique():,}")
    print(f"Unique customers: {df['customer_id'].nunique():,}")
    print(f"Countries: {df['country'].nunique():,}")

    print("\nSUCCESS: All validation checks passed!")


if __name__ == "__main__":
    validate_dataset()
