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

from app.llm.response_generator import (
    EnterpriseResponseGenerator
)

# INITIALIZE COMPONENTS

loader = EnterpriseDocumentLoader()

metadata_manager = MetadataManager()

chunker = EnterpriseChunker()

reranker = EnterpriseReranker()

response_generator = (
    EnterpriseResponseGenerator()
)

# LOAD DOCUMENT

FILE_PATH = "data/raw/Rise_Policy_Wordings.pdf"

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

query = input(
    "\nEnter your question: "
)

# RETRIEVE

retrieved_results = retriever.retrieve(
    query=query,
    top_k=10
)

# RERANK

reranked_results = reranker.rerank(
    query=query,
    retrieved_results=retrieved_results,
    top_k=5
)

# GENERATE RESPONSE

response = response_generator.generate(
    query=query,
    reranked_results=reranked_results
)

print("\nAI RESPONSE:\n")

print(response["answer"])

print("\nCITATIONS:\n")

for citation in response["citations"]:

    print(citation)