from app.retrieval.vector_store import (
    ChromaVectorStore
)

db = ChromaVectorStore()

results = db.get_all_documents()

print("\nTOTAL DOCUMENTS:")
print(len(results["documents"]))