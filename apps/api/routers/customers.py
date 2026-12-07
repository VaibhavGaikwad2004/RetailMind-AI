
from fastapi import APIRouter, Query, Request
from fastapi.encoders import jsonable_encoder

router = APIRouter(
    prefix="/api/v1/customers",
    tags=["Customers"]
)


@router.get("/segments")
def get_customer_segments(request: Request):
    """Return customer segment performance."""

    analytics = request.app.state.analytics

    df = analytics.customer_segment_performance()

    df = df.reset_index()

    return {
        "success": True,
        "count": len(df),
        "data": jsonable_encoder(
            df.to_dict(orient="records")
        )
    }


@router.get("/top")
def get_top_customers(
    request: Request,
    limit: int = Query(default=10, ge=1, le=50)
):
    """Return highest-spending customers."""

    analytics = request.app.state.analytics

    df = analytics.top_customers(top_n=limit)

    df = df.reset_index()

    return {
        "success": True,
        "count": len(df),
        "data": jsonable_encoder(
            df.to_dict(orient="records")
        )
    }
