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


class EnterpriseIngestionPipeline:

    def __init__(self):

        self.loader = (
            EnterpriseDocumentLoader()
        )

        self.metadata_manager = (
            MetadataManager()
        )

        self.chunker = (
            EnterpriseChunker()
        )

        self.vector_store = (
            ChromaVectorStore()
        )

    def ingest_pdf(
        self,
        file_path
    ):

        documents = self.loader.load_pdf(
            file_path
        )

        documents = (
            self.metadata_manager
            .enrich_metadata(
                documents,
                source_type="pdf"
            )
        )

        chunks = (
            self.chunker.split_documents(
                documents
            )
        )

        self.vector_store.add_documents(
            chunks
        )

        return {
            "status": "success",
            "chunks_stored": len(chunks)
        }

    def ingest_docx(
        self,
        file_path
    ):

        documents = self.loader.load_docx(
            file_path
        )

        documents = (
            self.metadata_manager
            .enrich_metadata(
                documents,
                source_type="docx"
            )
        )

        chunks = (
            self.chunker.split_documents(
                documents
            )
        )

        self.vector_store.add_documents(
            chunks
        )

        return {
            "status": "success",
            "chunks_stored": len(chunks)
        }