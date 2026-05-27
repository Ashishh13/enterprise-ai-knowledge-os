from app.retrieval.retriever import (
    EnterpriseRetriever
)

from app.reranking.reranker import (
    EnterpriseReranker
)

from app.llm.response_generator import (
    EnterpriseResponseGenerator
)


class EnterpriseQueryPipeline:

    def __init__(self):

        self.retriever = (
            EnterpriseRetriever()
        )

        self.reranker = (
            EnterpriseReranker()
        )

        self.response_generator = (
            EnterpriseResponseGenerator()
        )

    def ask(
        self,
        query,
        top_k=10
    ):

        retrieved_results = (
            self.retriever.retrieve(
                query=query,
                top_k=top_k
            )
        )

        documents = (
            retrieved_results["documents"][0]
        )

        metadatas = (
            retrieved_results["metadatas"][0]
        )

        formatted_results = []

        for idx, doc in enumerate(
            documents
        ):

            formatted_results.append({
                "content": doc,
                "metadata": metadatas[idx]
            })

        reranked_results = (
            self.reranker.rerank(
                query=query,
                retrieved_results=formatted_results,
                top_k=5
            )
        )

        response = (
            self.response_generator.generate(
                query=query,
                reranked_results=reranked_results
            )
        )

        return response