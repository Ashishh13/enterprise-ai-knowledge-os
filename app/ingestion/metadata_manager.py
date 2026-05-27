import uuid
from datetime import datetime


class MetadataManager:

    def enrich_metadata(
        self,
        documents,
        source_type
    ):

        enriched_docs = []

        for idx, doc in enumerate(documents):

            metadata = doc.metadata or {}

            metadata.update({
                "document_id": str(uuid.uuid4()),
                "source_type": source_type,
                "ingestion_time": str(datetime.utcnow()),
                "chunk_index": idx
            })

            doc.metadata = metadata

            enriched_docs.append(doc)

        return enriched_docs