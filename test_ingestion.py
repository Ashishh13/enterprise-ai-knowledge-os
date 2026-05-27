from app.ingestion.document_loader import (
    EnterpriseDocumentLoader
)

from app.ingestion.metadata_manager import (
    MetadataManager
)

from app.ingestion.chunker import (
    EnterpriseChunker
)

loader = EnterpriseDocumentLoader()

metadata_manager = MetadataManager()

chunker = EnterpriseChunker()

# CHANGE THIS
FILE_PATH = "data/raw/Rrochere_data.pdf"

# LOAD DOCUMENT
documents = loader.load_pdf(FILE_PATH)

FILE_PATH = "data/raw/crime_connect_final_miniproject_report.docx"
documents = loader.load_docx(FILE_PATH)

print(f"\nLoaded Documents: {len(documents)}")

# ENRICH METADATA
documents = metadata_manager.enrich_metadata(
    documents,
    source_type="pdf"
)

print("\nMetadata Example:")
print(documents[0].metadata)

# CHUNK DOCUMENTS
chunks = chunker.split_documents(documents)

print(f"\nGenerated Chunks: {len(chunks)}")

print("\nSample Chunk:\n")

print(chunks[0].page_content[:500])

print("\nChunk Metadata:\n")

print(chunks[0].metadata)