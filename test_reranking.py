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

from app.reranking.reranker import (
    EnterpriseReranker
)

# INITIALIZE COMPONENTS

loader = EnterpriseDocumentLoader()

metadata_manager = MetadataManager()

chunker = EnterpriseChunker()

reranker = EnterpriseReranker()

# LOAD DOCUMENT

FILE_PATH = "data/raw/crime_connect_final_miniproject_report.pdf"

documents = loader.load_pdf(
    FILE_PATH
)

# ENRICH METADATA

documents = metadata_manager.enrich_metadata(
    documents,
    source_type="pdf"
)

# CHUNKING

chunks = chunker.split_documents(
    documents
)

# HYBRID RETRIEVAL

retriever = HybridRetriever(
    chunks
)

# USER QUERY

query = "What methods are used to address data privacy concerns?"

# RETRIEVE

retrieved_results = retriever.retrieve(
    query=query,
    top_k=10
)

print("\nINITIAL RETRIEVAL COUNT:")
print(len(retrieved_results))

# RERANK

reranked_results = reranker.rerank(
    query=query,
    retrieved_results=retrieved_results,
    top_k=5
)

print("\nTOP RERANKED RESULTS:\n")

for idx, result in enumerate(
    reranked_results
):

    print(f"\nRESULT {idx+1}")
    print("-" * 60)

    print(
        result["content"][:700]
    )

    print("\nRERANK SCORE:")
    print(result["rerank_score"])

    print("\nMETADATA:")
    print(result["metadata"])