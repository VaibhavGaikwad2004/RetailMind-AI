
from src.retailmind.genai.retail_analyst import ask_retailmind

question = "Which products need urgent replenishment? Explain why."

answer = ask_retailmind(question)

print("\n========== RETAILMIND AI ANALYST ==========\n")
print(answer)
