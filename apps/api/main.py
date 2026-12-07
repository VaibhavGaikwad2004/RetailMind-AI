
import logging
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from src.retailmind.agents.graph import RetailMindGraph
from src.retailmind.genai.analytics_engine import RetailAnalytics

from apps.api.routers.analytics import router as analytics_router
from apps.api.routers.customers import router as customers_router
from apps.api.routers.forecasting import router as forecasting_router
from apps.api.routers.inventory import router as inventory_router
from apps.api.routers.assistant import router as assistant_router


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing RetailMind AI services...")

    app.state.analytics = RetailAnalytics()
    app.state.retailmind = RetailMindGraph(
        analytics=app.state.analytics
    )

    logger.info("RetailMind AI services initialized.")

    yield


app = FastAPI(
    title="RetailMind AI API",
    description="AI-powered retail intelligence and business operations platform.",
    version="1.0.0",
    lifespan=lifespan,
)


# Configure allowed frontend origins.
cors_origins = os.getenv(
    "CORS_ORIGINS",
    "http://localhost:5173,"
    "http://127.0.0.1:5173,"
    "https://retail-mind-ai-eight.vercel.app",
)

allowed_origins = [
    origin.strip()
    for origin in cors_origins.split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register API routers.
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
        description="Ask a retail business question.",
    )


@app.get("/")
def root():
    return {
        "project": "RetailMind AI",
        "status": "running",
        "message": "RetailMind API is operational.",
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
            "answer": answer,
        }

    except Exception:
        logger.exception("Failed to process retail question.")

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing your question.",
        )
