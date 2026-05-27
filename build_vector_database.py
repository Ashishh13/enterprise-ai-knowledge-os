from app.ingestion.document_loader import (
    EnterpriseDocumentLoader
)

from app.ingestion.metadata_manager import (
    MetadataManager
)

from app.ingestion.chunker import (
    EnterpriseChunker
)

from app.retrieval.vector_store import (
    ChromaVectorStore
)

# INITIALIZE COMPONENTS

loader = EnterpriseDocumentLoader()

metadata_manager = MetadataManager()

chunker = EnterpriseChunker()

vector_store = ChromaVectorStore()

# CHANGE FILE PATH

FILE_PATH = "data/raw/crime_connect_final_miniproject_report.pdf"

# LOAD DOCUMENT

documents = loader.load_pdf(FILE_PATH)

print(f"\nLoaded Pages: {len(documents)}")

# ADD METADATA

documents = metadata_manager.enrich_metadata(
    documents,
    source_type="pdf"
)

# CHUNK DOCUMENTS

chunks = chunker.split_documents(
    documents
)

print(f"\nGenerated Chunks: {len(chunks)}")

# STORE INSIDE VECTOR DATABASE

vector_store.add_documents(chunks)

print("\nDocuments stored in ChromaDB successfully.")