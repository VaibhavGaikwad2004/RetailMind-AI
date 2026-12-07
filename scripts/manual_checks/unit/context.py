
from src.retailmind.genai.context_builder import build_retail_context

context = build_retail_context()

print(context)

print("\nContext length:", len(context), "characters")
print("\nContext builder test successful!")
