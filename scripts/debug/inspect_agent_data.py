
import pandas as pd
from pathlib import Path

files = [
    "reports/forecasting/validated_model_leaderboard.csv",
    "reports/forecasting/rolling_validation_results.csv",
    "data/processed/forecast_based_inventory_recommendations.csv",
    "data/processed/inventory_optimization_results.csv",
    "reports/forecasting/inventory_risk_assessment.csv",
]

for file in files:
    path = Path(file)

    print("\n" + "=" * 75)
    print("FILE:", file)
    print("=" * 75)

    if not path.exists():
        print("FILE NOT FOUND")
        continue

    df = pd.read_csv(path)

    print("Shape:", df.shape)
    print("Columns:", df.columns.tolist())
    print("\nSample records:")
    print(df.head(3).to_string(index=False))
