
from typing import Any, TypedDict


class RetailMindState(TypedDict, total=False):
    """
    Shared state passed between RetailMind LangGraph nodes.
    """

    # Original user question
    question: str

    # Intent detected by the supervisor
    intent: str

    # Structured analytics output, when applicable
    analytics_data: Any

    # Final response returned to the user
    response: str

    # Track which agent handled the request
    agent_name: str

    # Capture errors during execution
    error: str
