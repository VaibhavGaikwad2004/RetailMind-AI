
from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class ForecastingAgent:

    def __init__(self):

        self.leaderboard_path = (
            PROJECT_ROOT
            / "reports"
            / "forecasting"
            / "validated_model_leaderboard.csv"
        )

        self.validation_path = (
            PROJECT_ROOT
            / "reports"
            / "forecasting"
            / "rolling_validation_results.csv"
        )

        self.leaderboard = pd.read_csv(self.leaderboard_path)
        self.validation = pd.read_csv(self.validation_path)

    def model_performance(self):

        df = self.leaderboard.sort_values(
            "average_WAPE"
        )

        lines = [
            "## Forecasting Model Performance",
            "",
            "Models ranked by average WAPE (lower is better).",
            "",
            "| Product | Model | MAE | RMSE | WAPE |",
            "|---|---|---:|---:|---:|",
        ]

        for _, row in df.iterrows():

            lines.append(
                f"| {row['stock_code']} "
                f"| {row['model']} "
                f"| {row['average_MAE']:.2f} "
                f"| {row['average_RMSE']:.2f} "
                f"| {row['average_WAPE']:.2f}% |"
            )

        lines.extend([
            "",
            "These metrics are averages across rolling validation windows.",
            "They represent historical validation performance, not guaranteed future accuracy."
        ])

        return "\n".join(lines)

    def product_performance(self, stock_code):

        stock_code = str(stock_code).upper().strip()

        df = self.leaderboard[
            self.leaderboard["stock_code"].astype(str).str.upper()
            == stock_code
        ]

        if df.empty:
            return f"No forecasting evaluation found for product {stock_code}."

        row = df.iloc[0]

        return (
            f"## Forecast Performance: {stock_code}\n\n"
            f"- **Selected model:** {row['model']}\n"
            f"- **Average MAE:** {row['average_MAE']:.2f}\n"
            f"- **Average RMSE:** {row['average_RMSE']:.2f}\n"
            f"- **Average WAPE:** {row['average_WAPE']:.2f}%\n"
            f"- **WAPE standard deviation:** {row['WAPE_std']:.2f}\n\n"
            "These are historical rolling-validation metrics, not guarantees."
        )

    def answer(self, question):

        question = question.lower()

        # Extract a product code when the question contains one.
        for code in self.leaderboard["stock_code"].astype(str):

            if code.lower() in question:
                return self.product_performance(code)

        if any(word in question for word in [
            "best", "performance", "models", "accuracy",
            "wape", "mae", "rmse", "compare"
        ]):
            return self.model_performance()

        return (
            "I can answer questions about forecasting model "
            "performance and evaluated product-level metrics."
        )
