
from pathlib import Path

import pandas as pd
from fastapi import APIRouter
from fastapi.encoders import jsonable_encoder

router = APIRouter(
    prefix="/api/v1/inventory",
    tags=["Inventory"]
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]

RECOMMENDATIONS_PATH = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "forecast_based_inventory_recommendations.csv"
)

RISKS_PATH = (
    PROJECT_ROOT
    / "reports"
    / "forecasting"
    / "inventory_risk_assessment.csv"
)


@router.get("/recommendations")
def get_inventory_recommendations():

    if not RECOMMENDATIONS_PATH.exists():
        return {
            "success": False,
            "message": "Inventory recommendations file not found."
        }

    df = pd.read_csv(RECOMMENDATIONS_PATH)

    return {
        "success": True,
        "count": len(df),
        "data": jsonable_encoder(
            df.to_dict(orient="records")
        )
    }


@router.get("/risks")
def get_inventory_risks():

    if not RISKS_PATH.exists():
        return {
            "success": False,
            "message": "Inventory risk assessment file not found."
        }

    df = pd.read_csv(RISKS_PATH)

    return {
        "success": True,
        "count": len(df),
        "data": jsonable_encoder(
            df.to_dict(orient="records")
        )
    }
