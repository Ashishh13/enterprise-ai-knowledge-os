from app.ingestion.document_loader import (
    EnterpriseDocumentLoader
)

from app.ingestion.metadata_manager import (
    MetadataManager
)

from app.ingestion.chunker import (
    EnterpriseChunker
)

from app.retrieval.hybrid_retriever import (
    HybridRetriever
)

# LOADERS

loader = EnterpriseDocumentLoader()

metadata_manager = MetadataManager()

chunker = EnterpriseChunker()

# LOAD DOCUMENT

FILE_PATH = "data/raw/crime_connect_final_miniproject_report.pdf"

documents = loader.load_pdf(
    FILE_PATH
)

# METADATA

documents = metadata_manager.enrich_metadata(
    documents,
    source_type="pdf"
)

# CHUNKING

chunks = chunker.split_documents(
    documents
)

print(f"\nGenerated Chunks: {len(chunks)}")

# HYBRID RETRIEVER

retriever = HybridRetriever(
    chunks
)

# TEST QUERY

query = "How does the project address data privacy concerns?"

results = retriever.retrieve(
    query=query,
    top_k=3
)

print("\nQUERY:")
print(query)

print("\nRESULTS:\n")

for idx, result in enumerate(results):

    print(f"\nRESULT {idx+1}")
    print("-" * 60)

    print(result["content"][:700])

    print("\nMETADATA:")
    print(result["metadata"])