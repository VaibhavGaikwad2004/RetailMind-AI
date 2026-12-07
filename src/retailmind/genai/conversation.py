
from src.retailmind.genai.groq_client import ask_groq
from src.retailmind.genai.context_builder import build_retail_context
from src.retailmind.genai.retail_analyst import SYSTEM_PROMPT


class RetailConversation:

    def __init__(self):
        self.history = []

    def ask(self, question: str) -> str:

        if not question or not question.strip():
            raise ValueError("Please enter a valid question.")

        # Load business context
        context = build_retail_context()

        # Prepare conversation messages
        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT + "\n\nBUSINESS CONTEXT:\n" + context
            }
        ]

        # Include previous conversation
        messages.extend(self.history)

        # Add current question
        messages.append({
            "role": "user",
            "content": question
        })

        # Get response from Groq
        from src.retailmind.genai.groq_client import client
        import os

        response = client.chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
            messages=messages,
            temperature=0.2,
            max_tokens=1500
        )

        answer = response.choices[0].message.content

        # Store conversation
        self.history.append({
            "role": "user",
            "content": question
        })

        self.history.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    def reset(self):
        """Clear conversation history."""
        self.history.clear()
