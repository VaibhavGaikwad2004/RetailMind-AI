
from src.retailmind.rag.document_loader import DocumentLoader
from src.retailmind.rag.embedding_engine import EmbeddingEngine
from src.retailmind.rag.vector_store import VectorStore
from src.retailmind.genai.groq_client import ask_groq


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
        self.embedding_engine = EmbeddingEngine()
        self.vector_store = VectorStore()

    def ingest_document(self, file_path):
        chunks = self.loader.load_and_chunk(file_path)

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.embedding_engine.generate_embeddings(texts)

        stored_count = self.vector_store.add_documents(
            chunks, embeddings
        )

        return {
            "source": file_path,
            "chunks_processed": len(chunks),
            "chunks_stored": stored_count,
            "total_documents": self.vector_store.get_document_count()
        }

    def retrieve(self, question, top_k=3):
        query_embedding = self.embedding_engine.generate_embedding(
            question
        )

        return self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

    def ask(self, question, top_k=3):

        if not question or not question.strip():
            return "Please enter a valid question."

        retrieved_chunks = self.retrieve(question, top_k=top_k)

        if not retrieved_chunks:
            return "The knowledge base is empty. Please ingest documents first."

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
