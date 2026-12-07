
from pathlib import Path

import pandas as pd
from fastapi import APIRouter, Query
from fastapi.encoders import jsonable_encoder

router = APIRouter(
    prefix="/api/v1/forecasting",
    tags=["Forecasting"]
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]

LEADERBOARD_PATH = (
    PROJECT_ROOT
    / "reports"
    / "forecasting"
    / "validated_model_leaderboard.csv"
)


@router.get("/performance")
def get_forecasting_performance(
    limit: int = Query(default=50, ge=1, le=100)
):
    """Return validated forecasting model performance."""

    if not LEADERBOARD_PATH.exists():
        return {
            "success": False,
            "message": "Forecasting leaderboard not found."
        }

    df = pd.read_csv(LEADERBOARD_PATH)

    df = df.head(limit)

    return {
        "success": True,
        "count": len(df),
        "data": jsonable_encoder(
            df.to_dict(orient="records")
        )
    }
