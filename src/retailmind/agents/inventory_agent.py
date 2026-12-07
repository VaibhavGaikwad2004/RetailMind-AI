
from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]

SYNTHETIC_DATA_NOTE = (
    "Inventory stock quantities, supplier lead times, and costs "
    "are synthetic demonstration inputs, not live operational data."
)


class InventoryAgent:

    def __init__(self):

        recommendations_path = (
            PROJECT_ROOT
            / "data"
            / "processed"
            / "forecast_based_inventory_recommendations.csv"
        )

        risk_path = (
            PROJECT_ROOT
            / "reports"
            / "forecasting"
            / "inventory_risk_assessment.csv"
        )

        self.recommendations = pd.read_csv(recommendations_path)
        self.risk = pd.read_csv(risk_path)

        recommendation_columns = {
            "stock_code",
            "product_name",
            "current_stock",
            "supplier_lead_time_days",
            "forecast_lead_time_demand",
            "safety_stock",
            "forecast_reorder_point",
            "forecast_order_qty",
            "forecast_order_cost",
        }

        risk_columns = {
            "stock_code",
            "current_stock",
            "forecast_daily_demand",
            "supplier_lead_time_days",
            "inventory_risk",
        }

        self._validate_data(
            self.recommendations,
            recommendation_columns,
            "inventory recommendations",
        )

        self._validate_data(
            self.risk,
            risk_columns,
            "inventory risk assessment",
        )

    @staticmethod
    def _validate_data(df, required_columns, dataset_name):

        missing = required_columns - set(df.columns)

        if missing:
            raise ValueError(
                f"Missing columns in {dataset_name}: "
                f"{sorted(missing)}"
            )

        if df.empty:
            raise ValueError(
                f"{dataset_name} contains no records."
            )

        if df["stock_code"].isna().any():
            raise ValueError(
                f"{dataset_name} contains missing stock codes."
            )

        if df["stock_code"].astype(str).duplicated().any():
            raise ValueError(
                f"{dataset_name} contains duplicate stock codes."
            )

    @staticmethod
    def currency(value):
        return f"£{value:,.2f}"

    @staticmethod
    def historical_note():
        return (
            "\n\n"
            + SYNTHETIC_DATA_NOTE
        )

    # -----------------------------------------
    # INVENTORY OVERVIEW
    # -----------------------------------------

    def inventory_overview(self):

        df = self.recommendations.merge(
            self.risk[["stock_code", "inventory_risk"]],
            on="stock_code",
            how="left",
            validate="one_to_one",
        )

        df["inventory_risk"] = (
            df["inventory_risk"].fillna("UNKNOWN")
        )

        lines = [
            "## Inventory Risk and Replenishment Overview",
            "",
            "| Product | Stock | Risk | Lead time | Order quantity | Estimated cost |",
            "|---|---:|---|---:|---:|---:|",
        ]

        for _, row in df.iterrows():

            lines.append(
                f"| {row['stock_code']} "
                f"| {row['current_stock']:,.0f} "
                f"| {row['inventory_risk']} "
                f"| {row['supplier_lead_time_days']} days "
                f"| {row['forecast_order_qty']:,.0f} "
                f"| {self.currency(row['forecast_order_cost'])} |"
            )

        total_qty = df["forecast_order_qty"].sum()
        total_cost = df["forecast_order_cost"].sum()

        lines.extend([
            "",
            f"**Total recommended order quantity:** {total_qty:,.0f} units",
            f"**Estimated procurement cost:** {self.currency(total_cost)}",
        ])

        return "\n".join(lines) + self.historical_note()

    # -----------------------------------------
    # CRITICAL INVENTORY
    # -----------------------------------------

    def critical_inventory(self):

        severity_order = {
            "CRITICAL": 0,
            "HIGH": 1,
        }

        df = self.risk[
            self.risk["inventory_risk"].isin(
                ["CRITICAL", "HIGH"]
            )
        ].copy()

        if df.empty:
            return (
                "No critical or high-risk inventory items were identified."
                + self.historical_note()
            )

        df["_severity"] = (
            df["inventory_risk"].map(severity_order)
        )

        df = df.sort_values(
            ["_severity", "forecast_daily_demand"],
            ascending=[True, False],
        )

        lines = [
            "## Critical Inventory Risks",
            "",
            "| Product | Current stock | Daily demand | Lead time | Risk |",
            "|---|---:|---:|---:|---|",
        ]

        for _, row in df.iterrows():

            lines.append(
                f"| {row['stock_code']} "
                f"| {row['current_stock']:,.0f} "
                f"| {row['forecast_daily_demand']:.2f} "
                f"| {row['supplier_lead_time_days']} days "
                f"| {row['inventory_risk']} |"
            )

        return "\n".join(lines) + self.historical_note()

    # -----------------------------------------
    # REORDER RECOMMENDATIONS
    # -----------------------------------------

    def reorder_recommendations(self):

        df = self.recommendations[
            self.recommendations["forecast_order_qty"] > 0
        ].copy()

        if df.empty:
            return (
                "No products currently require replenishment."
                + self.historical_note()
            )

        lines = [
            "## Recommended Inventory Replenishment",
            "",
            "| Product | Current stock | Reorder point | Order quantity | Estimated cost |",
            "|---|---:|---:|---:|---:|",
        ]

        for _, row in df.iterrows():

            lines.append(
                f"| {row['stock_code']} "
                f"| {row['current_stock']:,.0f} "
                f"| {row['forecast_reorder_point']:,.0f} "
                f"| {row['forecast_order_qty']:,.0f} "
                f"| {self.currency(row['forecast_order_cost'])} |"
            )

        total_qty = df["forecast_order_qty"].sum()
        total_cost = df["forecast_order_cost"].sum()

        lines.extend([
            "",
            f"**Total recommended order quantity:** {total_qty:,.0f} units",
            f"**Estimated procurement cost:** {self.currency(total_cost)}",
        ])

        return "\n".join(lines) + self.historical_note()

    # -----------------------------------------
    # PRODUCT-SPECIFIC INVENTORY
    # -----------------------------------------

    def product_inventory(self, stock_code):

        stock_code = str(stock_code).strip().upper()

        df = self.recommendations[
            self.recommendations["stock_code"].astype(str).str.strip().str.upper()
            == stock_code
        ]

        if df.empty:
            return (
                f"No inventory record found for product {stock_code}."
            )

        row = df.iloc[0]

        risk_row = self.risk[
            self.risk["stock_code"].astype(str).str.strip().str.upper()
            == stock_code
        ]

        risk = (
            risk_row.iloc[0]["inventory_risk"]
            if not risk_row.empty
            else "Unknown"
        )

        return (
            f"## Inventory Details: {stock_code}\n\n"
            f"- **Product:** {row['product_name']}\n"
            f"- **Current stock:** {row['current_stock']:,.0f}\n"
            f"- **Supplier lead time:** {row['supplier_lead_time_days']} days\n"
            f"- **Forecast lead-time demand:** {row['forecast_lead_time_demand']:,.2f}\n"
            f"- **Safety stock:** {row['safety_stock']:,.0f}\n"
            f"- **Forecast reorder point:** {row['forecast_reorder_point']:,.0f}\n"
            f"- **Recommended order quantity:** {row['forecast_order_qty']:,.0f}\n"
            f"- **Estimated order cost:** {self.currency(row['forecast_order_cost'])}\n"
            f"- **Inventory risk:** {risk}"
            + self.historical_note()
        )

    # -----------------------------------------
    # QUESTION ROUTING
    # -----------------------------------------

    def answer(self, question):

        if not isinstance(question, str) or not question.strip():
            return "Please enter a valid inventory question."

        question = question.strip().lower()

        # Match exact product codes, not arbitrary substrings.
        codes = sorted(
            self.recommendations["stock_code"].astype(str).str.strip(),
            key=len,
            reverse=True,
        )

        padded_question = f" {question} "

        for code in codes:

            normalized_code = code.lower()

            if (
                f" {normalized_code} " in padded_question
                or f"({normalized_code})" in question
                or f"#{normalized_code}" in question
            ):
                return self.product_inventory(code)

        if any(word in question for word in [
            "critical", "high risk", "stockout", "risk"
        ]):
            return self.critical_inventory()

        if any(word in question for word in [
            "reorder", "replenishment", "order quantity",
            "procurement", "how much stock"
        ]):
            return self.reorder_recommendations()

        if any(word in question for word in [
            "overview", "inventory", "stock", "products"
        ]):
            return self.inventory_overview()

        return (
            "I can answer questions about inventory levels, "
            "inventory risk and replenishment recommendations."
        )
