
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.retailmind.rag.document_loader import DocumentLoader
from src.retailmind.genai.groq_client import ask_groq


PROJECT_ROOT = Path(__file__).resolve().parents[3]

KNOWLEDGE_PATH = (
    PROJECT_ROOT / "data" / "knowledge_base" / "retail_policy.txt"
)

MAX_RETRIEVAL_DISTANCE = 0.65

SYSTEM_PROMPT = """
You are RetailMind AI's knowledge assistant.

Answer questions using ONLY the retrieved knowledge-base context.

RULES:
1. Do not invent facts absent from the context.
2. If the context does not contain the answer, clearly say so.
3. Explain answers in simple, professional language.
4. Distinguish documented facts from your own explanations.
5. Do not present synthetic inventory information as real.
6. Do not present historical information as current information.
7. Never invent numerical values, policies, or business rules.
"""


class RAGPipeline:

    def __init__(self):
        self.loader = DocumentLoader()
        self.chunks = []
        self.vectorizer = None
        self.document_matrix = None
        self.indexed = False

    def _build_index(self):

        if not self.chunks:
            self.vectorizer = None
            self.document_matrix = None
            self.indexed = True
            return

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            token_pattern=r"(?u)\b\w+\b"
        )

        self.document_matrix = self.vectorizer.fit_transform(
            [chunk["text"] for chunk in self.chunks]
        )

        self.indexed = True

    def _ensure_indexed(self):

        if self.indexed:
            return

        if KNOWLEDGE_PATH.is_file():
            self.ingest_document(KNOWLEDGE_PATH)
        else:
            self.indexed = True

    def ingest_document(self, file_path):

        new_chunks = self.loader.load_and_chunk(file_path)

        existing_ids = {
            (chunk["source"], chunk["chunk_id"])
            for chunk in self.chunks
        }

        for chunk in new_chunks:
            identifier = (
                chunk["source"],
                chunk["chunk_id"]
            )

            if identifier not in existing_ids:
                self.chunks.append(chunk)

        self.indexed = False
        self._build_index()

        return {
            "source": str(file_path),
            "chunks_processed": len(new_chunks),
            "chunks_stored": len(new_chunks),
            "total_documents": len(self.chunks)
        }

    def retrieve(self, question, top_k=3):

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be positive.")

        self._ensure_indexed()

        if not self.chunks or self.vectorizer is None:
            return []

        query_vector = self.vectorizer.transform([question])

        similarities = cosine_similarity(
            query_vector,
            self.document_matrix
        )[0]

        ranked_indices = similarities.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:

            similarity = float(similarities[index])

            results.append({
                "text": self.chunks[index]["text"],
                "metadata": {
                    "source": self.chunks[index]["source"],
                    "chunk_id": self.chunks[index]["chunk_id"]
                },
                "distance": 1.0 - similarity
            })

        return results

    def ask(self, question, top_k=3):

        if not question or not question.strip():
            return "Please enter a valid question."

        retrieved_chunks = self.retrieve(
            question,
            top_k=top_k
        )

        if not retrieved_chunks:
            return {
                "question": question,
                "answer": "The knowledge base is empty or unavailable.",
                "sources": [],
                "retrieved_chunks": 0,
                "retrieval_status": "empty_knowledge_base"
            }

        relevant_chunks = [
            chunk for chunk in retrieved_chunks
            if chunk["distance"] <= MAX_RETRIEVAL_DISTANCE
        ]

        if not relevant_chunks:
            return {
                "question": question,
                "answer": (
                    "The knowledge base does not contain sufficiently "
                    "relevant information to answer this question."
                ),
                "sources": [],
                "retrieved_chunks": 0,
                "best_distance": retrieved_chunks[0]["distance"],
                "retrieval_status": "insufficient_relevance"
            }

        context = "\n\n".join(
            chunk["text"] for chunk in relevant_chunks
        )

        prompt = f"""
KNOWLEDGE BASE CONTEXT:

{context}

USER QUESTION:

{question}

Answer using the provided context only.
"""

        answer = ask_groq(
            prompt=prompt,
            system_prompt=SYSTEM_PROMPT
        )

        return {
            "question": question,
            "answer": answer,
            "sources": list(dict.fromkeys(
                chunk["metadata"]["source"]
                for chunk in relevant_chunks
            )),
            "retrieved_chunks": len(relevant_chunks),
            "best_distance": relevant_chunks[0]["distance"],
            "retrieval_status": "relevant_context_found"
        }

    def get_document_count(self):
        self._ensure_indexed()
        return len(self.chunks)
