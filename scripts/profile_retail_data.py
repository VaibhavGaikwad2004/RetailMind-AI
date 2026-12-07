
from pathlib import Path
import json

import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

ROOT_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = (
    ROOT_DIR
    / "data"
    / "raw"
    / "uci"
    / "online_retail_II.xlsx"
)

PROCESSED_DIR = ROOT_DIR / "data" / "processed"
REPORT_DIR = ROOT_DIR / "reports" / "day1"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

def load_retail_data(file_path: Path) -> pd.DataFrame:

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    print("Loading Excel workbook...")

    sheets = pd.read_excel(
        file_path,
        sheet_name=None,
        engine="openpyxl"
    )

    frames = []

    for sheet_name, frame in sheets.items():

        print(
            f"Loaded sheet: {sheet_name} | "
            f"Rows: {len(frame):,}"
        )

        frame.columns = [
            str(column).strip().lower().replace(" ", "_")
            for column in frame.columns
        ]

        frames.append(frame)

    data = pd.concat(
        frames,
        ignore_index=True
    )

    return data


# --------------------------------------------------
# 3. STANDARDIZE COLUMN NAMES
# --------------------------------------------------

def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:

    aliases = {
        "invoice": "invoice_id",
        "invoiceno": "invoice_id",
        "stockcode": "stock_code",
        "description": "description",
        "quantity": "quantity",
        "invoicedate": "invoice_datetime",
        "price": "unit_price",
        "unitprice": "unit_price",
        "customer_id": "customer_id",
        "customerid": "customer_id",
        "country": "country"
    }

    df = df.rename(columns=aliases)

    required = {
        "invoice_id",
        "stock_code",
        "description",
        "quantity",
        "invoice_datetime",
        "unit_price",
        "customer_id",
        "country"
    }

    missing_columns = required - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing expected columns: {missing_columns}"
        )

    return df


# --------------------------------------------------
# 4. INITIAL DATA QUALITY REPORT
# --------------------------------------------------

def generate_quality_report(
    df: pd.DataFrame
) -> dict:

    dates = pd.to_datetime(
        df["invoice_datetime"],
        errors="coerce"
    )

    invoice_ids = df["invoice_id"].astype("string")

    report = {
        "total_rows": int(len(df)),

        "total_columns": int(len(df.columns)),

        "columns": list(df.columns),

        "missing_values": {
            column: int(count)
            for column, count
            in df.isnull().sum().items()
        },

        "duplicate_rows": int(
            df.duplicated().sum()
        ),

        "cancelled_invoices": int(
            invoice_ids.str.startswith(
                "C",
                na=False
            ).sum()
        ),

        "non_positive_quantity": int(
            (pd.to_numeric(
                df["quantity"],
                errors="coerce"
            ) <= 0).sum()
        ),

        "non_positive_price": int(
            (pd.to_numeric(
                df["unit_price"],
                errors="coerce"
            ) <= 0).sum()
        ),

        "invalid_dates": int(
            dates.isna().sum()
        ),

        "unique_products": int(
            df["stock_code"].nunique()
        ),

        "unique_customers": int(
            df["customer_id"].nunique()
        ),

        "unique_countries": int(
            df["country"].nunique()
        ),

        "date_range": {
            "start": str(dates.min()),
            "end": str(dates.max())
        }
    }

    return report


# --------------------------------------------------
# 5. CLEAN TRANSACTION DATA
# --------------------------------------------------

def clean_retail_data(
    df: pd.DataFrame
) -> pd.DataFrame:

    data = df.copy()

    # Preserve IDs as strings
    data["invoice_id"] = (
        data["invoice_id"].astype("string").str.strip()
    )

    data["stock_code"] = (
        data["stock_code"].astype("string").str.strip()
    )

    # Convert dates and numeric columns
    data["invoice_datetime"] = pd.to_datetime(
        data["invoice_datetime"],
        errors="coerce"
    )

    data["quantity"] = pd.to_numeric(
        data["quantity"],
        errors="coerce"
    )

    data["unit_price"] = pd.to_numeric(
        data["unit_price"],
        errors="coerce"
    )

    data["customer_id"] = pd.to_numeric(
        data["customer_id"],
        errors="coerce"
    ).astype("Int64")

    # Remove rows with essential invalid fields
    data = data.dropna(
        subset=[
            "invoice_id",
            "stock_code",
            "invoice_datetime",
            "quantity",
            "unit_price"
        ]
    )

    # Exclude cancellation invoices
    data = data[
        ~data["invoice_id"].str.startswith(
            "C",
            na=False
        )
    ]

    # Retain normal positive sales only
    data = data[
        (data["quantity"] > 0)
        & (data["unit_price"] > 0)
    ]

    # Revenue calculation
    data["revenue"] = (
        data["quantity"] * data["unit_price"]
    )

    # Additional useful date features
    data["year"] = data["invoice_datetime"].dt.year
    data["month"] = data["invoice_datetime"].dt.month
    data["day"] = data["invoice_datetime"].dt.day
    data["day_of_week"] = (
        data["invoice_datetime"].dt.day_of_week
    )

    data = data.reset_index(drop=True)

    return data


# --------------------------------------------------
# 6. MAIN EXECUTION
# --------------------------------------------------

def main():

    print("\nRETAILMIND AI - DATA INSPECTION")
    print("=" * 50)

    raw_data = load_retail_data(RAW_FILE)

    raw_data = standardize_columns(raw_data)

    print("\nRAW DATA SHAPE:", raw_data.shape)

    raw_report = generate_quality_report(raw_data)

    cleaned_data = clean_retail_data(raw_data)

    print("\nCLEANED DATA SHAPE:", cleaned_data.shape)

    clean_report = generate_quality_report(
        cleaned_data
    )

    clean_report["total_revenue_gbp"] = round(
        float(cleaned_data["revenue"].sum()),
        2
    )

    clean_report["average_transaction_line_revenue_gbp"] = round(
        float(cleaned_data["revenue"].mean()),
        2
    )

    final_report = {
        "raw_data": raw_report,
        "cleaned_data": clean_report
    }

    report_file = REPORT_DIR / "data_quality_report.json"

    with open(
        report_file,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            final_report,
            file,
            indent=4,
            default=str
        )

    # Save processed data
    output_file = (
        PROCESSED_DIR
        / "retail_transactions.parquet"
    )

    cleaned_data.to_parquet(
        output_file,
        index=False,
        compression="snappy"
    )

    # Save a small preview for inspection
    cleaned_data.head(100).to_csv(
        REPORT_DIR / "cleaned_data_preview.csv",
        index=False
    )

    print("\nSUCCESS!")
    print("Processed dataset:", output_file)
    print("Quality report:", report_file)

    print("\nTOP 5 PRODUCTS BY REVENUE")

    top_products = (
        cleaned_data.groupby("description")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    print(top_products)

    print("\n" + "=" * 50)


if __name__ == "__main__":
    main()
