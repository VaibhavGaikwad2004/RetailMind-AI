
from src.retailmind.rag.document_loader import DocumentLoader
from src.retailmind.rag.embedding_engine import EmbeddingEngine
from src.retailmind.rag.vector_store import VectorStore


# 1. Load and chunk documents
loader = DocumentLoader(
    chunk_size=300,
    chunk_overlap=50
)

chunks = loader.load_and_chunk(
    "data/knowledge_base/retail_policy.txt"
)


# 2. Generate embeddings
embedding_engine = EmbeddingEngine()

texts = [chunk["text"] for chunk in chunks]

embeddings = embedding_engine.generate_embeddings(texts)


# 3. Store embeddings
vector_store = VectorStore()

stored_count = vector_store.add_documents(
    chunks,
    embeddings
)

print("\nStored documents:", stored_count)
print("Total documents in database:", vector_store.get_document_count())


# 4. Perform semantic search
query = "Which customers are valuable but may stop purchasing?"

query_embedding = embedding_engine.generate_embedding(query)

results = vector_store.search(
    query_embedding,
    top_k=3
)


# 5. Display retrieved results
print("\n========== SEARCH RESULTS ==========")

for result in results:

    print("\nSource:", result["metadata"]["source"])
    print("Chunk ID:", result["metadata"]["chunk_id"])
    print("Distance:", round(result["distance"], 4))
    print("Text:", result["text"])


print("\nSUCCESS: ChromaDB vector search working!")
