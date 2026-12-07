
from src.retailmind.rag.embedding_engine import EmbeddingEngine

engine = EmbeddingEngine()

texts = [
    "Critical inventory requires urgent replenishment.",
    "High-value loyal customers generate significant sales.",
    "Historical demand is used for product forecasting."
]

embeddings = engine.generate_embeddings(texts)

print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("First embedding sample:", embeddings[0][:5])

assert len(embeddings) == 3
assert len(embeddings[0]) == 384

print("\nSUCCESS: Embedding generation working!")
