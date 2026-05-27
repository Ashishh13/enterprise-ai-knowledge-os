from app.retrieval.vector_store import (
    ChromaVectorStore
)


class EnterpriseRetriever:

    def __init__(self):

        self.vector_store = (
            ChromaVectorStore()
        )

    def retrieve(
        self,
        query,
        top_k=5
    ):

        results = (
            self.vector_store
            .similarity_search(
                query=query,
                top_k=top_k
            )
        )

        if not results:

            return {
                "documents": [[]],
                "metadatas": [[]]
            }

        return results