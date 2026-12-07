
import logging

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field, field_validator

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/v1/assistant",
    tags=["AI Assistant"]
)


class AssistantRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="Ask RetailMind AI a business question."
    )

    @field_validator("question", mode="before")
    @classmethod
    def validate_question(cls, value):
        if isinstance(value, str):
            value = value.strip()

            if not value:
                raise ValueError(
                    "Question cannot be empty or contain only whitespace."
                )

        return value


@router.post("/ask")
def ask_retailmind(
    payload: AssistantRequest,
    request: Request
):
    """Process a business question using the RetailMind agent system."""

    try:
        retailmind = request.app.state.retailmind
        answer = retailmind.ask(payload.question)

        return {
            "success": True,
            "project": "RetailMind AI",
            "question": payload.question,
            "answer": answer
        }

    except Exception:
        logger.exception(
            "Failed to process RetailMind AI question."
        )

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred while processing your question. Please try again later."
        )
