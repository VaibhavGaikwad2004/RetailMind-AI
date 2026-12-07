
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel, Field

from src.retailmind.agents.graph import RetailMindGraph
from src.retailmind.genai.analytics_engine import RetailAnalytics
from apps.api.routers.analytics import router as analytics_router
from apps.api.routers.customers import router as customers_router
from apps.api.routers.forecasting import router as forecasting_router
from apps.api.routers.inventory import router as inventory_router
from apps.api.routers.assistant import router as assistant_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Initialize the agent system and analytics engine once.
    app.state.retailmind = RetailMindGraph()
    app.state.analytics = RetailAnalytics()

    yield


app = FastAPI(
    title="RetailMind AI API",
    description="AI-powered retail intelligence and business operations platform.",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register analytics endpoints.
app.include_router(analytics_router)
app.include_router(customers_router)
app.include_router(forecasting_router)
app.include_router(inventory_router)
app.include_router(assistant_router)

class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="Ask a retail business question."
    )


@app.get("/")
def root():
    return {
        "project": "RetailMind AI",
        "status": "running",
        "message": "RetailMind API is operational."
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        retailmind = app.state.retailmind
        answer = retailmind.ask(request.question)

        return {
            "project": "RetailMind AI",
            "question": request.question,
            "answer": answer
        }

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process question: {str(exc)}"
        )
