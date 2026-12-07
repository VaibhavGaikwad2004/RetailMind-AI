
from src.retailmind.rag.document_loader import DocumentLoader

loader = DocumentLoader(
    chunk_size=300,
    chunk_overlap=50
)

file_path = "data/knowledge_base/retail_policy.txt"

chunks = loader.load_and_chunk(file_path)

print("Total chunks:", len(chunks))

for chunk in chunks:

    print("\n" + "=" * 60)
    print("Chunk ID:", chunk["chunk_id"])
    print("Source:", chunk["source"])
    print("Text:", chunk["text"])
