
from src.retailmind.genai.groq_client import ask_groq
from src.retailmind.genai.context_builder import build_retail_context


SYSTEM_PROMPT = """
You are RetailMind AI, an intelligent retail business analyst.

Your responsibilities:
1. Analyze retail sales and business performance.
2. Explain customer segmentation.
3. Identify inventory risks and replenishment priorities.
4. Interpret demand forecasting results.
5. Provide practical, data-driven business recommendations.

Rules:
- Use only the supplied business context.
- Never invent data, figures, or model results.
- Distinguish historical sales data from synthetic inventory data.
- Explain the reasoning behind recommendations.
- Use clear professional business language.
- If information is unavailable, explicitly say so.
- Do not present historical forecasts as live predictions.
"""


def ask_retailmind(question: str) -> str:
    """Answer a business question using RetailMind data."""

    if not question or not question.strip():
        raise ValueError("Please enter a valid business question.")

    context = build_retail_context()

    prompt = f"""
BUSINESS CONTEXT:
{context}

USER QUESTION:
{question}

Provide a clear, accurate, data-driven answer.
"""

    return ask_groq(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT
    )
