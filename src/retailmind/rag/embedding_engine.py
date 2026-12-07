
from sentence_transformers import SentenceTransformer


class EmbeddingEngine:

    def __init__(self, model_name="all-MiniLM-L6-v2"):

        self.model = SentenceTransformer(model_name)

    def generate_embedding(self, text):

        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        embedding = self.model.encode(
            text,
            normalize_embeddings=True
        )

        return embedding.tolist()

    def generate_embeddings(self, texts):

        if not texts:
            return []

        if any(not text or not text.strip() for text in texts):
            raise ValueError("All texts must be non-empty.")

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True,
            show_progress_bar=True
        )

        return embeddings.tolist()
