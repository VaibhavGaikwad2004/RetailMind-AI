
from fastapi import APIRouter, Query, Request
from fastapi.encoders import jsonable_encoder

router = APIRouter(
    prefix="/api/v1/analytics",
    tags=["Analytics"]
)


@router.get("/overview")
def get_business_overview(request: Request):
    """Return overall retail business metrics."""

    analytics = request.app.state.analytics

    data = analytics.business_overview()

    return {
        "success": True,
        "data": jsonable_encoder(data)
    }


@router.get("/countries")
def get_country_performance(
    request: Request,
    limit: int = Query(default=10, ge=1, le=50)
):
    """Return country-wise sales performance."""

    analytics = request.app.state.analytics

    df = analytics.country_performance(top_n=limit)

    # Convert the country index into a regular column.
    df = df.reset_index()

    return {
        "success": True,
        "count": len(df),
        "data": jsonable_encoder(
            df.to_dict(orient="records")
        )
    }
