from app.retrieval.retriever import (
    EnterpriseRetriever
)

from app.retrieval.bm25_retriever import (
    BM25Retriever
)


class HybridRetriever:

    def __init__(
        self,
        chunks
    ):

        self.semantic_retriever = (
            EnterpriseRetriever()
        )

        self.bm25_retriever = (
            BM25Retriever()
        )

        self.bm25_retriever.add_documents(
            chunks
        )

    def retrieve(
        self,
        query,
        top_k=5
    ):

        semantic_results = (
            self.semantic_retriever.retrieve(
                query=query,
                top_k=top_k
            )
        )

        semantic_docs = (
            semantic_results["documents"][0]
        )

        semantic_metas = (
            semantic_results["metadatas"][0]
        )

        semantic_combined = []

        for idx, doc in enumerate(
            semantic_docs
        ):

            semantic_combined.append({
                "content": doc,
                "metadata": semantic_metas[idx],
                "source": "semantic"
            })

        bm25_results = (
            self.bm25_retriever.retrieve(
                query=query,
                top_k=top_k
            )
        )

        

        combined_results = (
            semantic_combined + bm25_results
        )

        return combined_results