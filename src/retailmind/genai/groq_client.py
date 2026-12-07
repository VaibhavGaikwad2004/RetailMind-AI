
import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

# Locate the project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

# Retrieve API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY not found. Check your project's .env file."
    )

# Initialize Groq client
client = Groq(api_key=api_key)



def ask_groq(prompt: str, system_prompt: str = None) -> str:
    """Send a prompt with optional system instructions to Groq."""

    messages = []

    if system_prompt:
        messages.append({
            "role": "system",
            "content": system_prompt
        })

    messages.append({
        "role": "user",
        "content": prompt
    })

    response = client.chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        messages=messages,
        temperature=0.2,
        max_tokens=1500
    )

    return response.choices[0].message.content
