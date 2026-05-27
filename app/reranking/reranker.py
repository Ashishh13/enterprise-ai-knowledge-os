from sentence_transformers import (
    CrossEncoder
)


class EnterpriseReranker:

    def __init__(
        self,
        model_name="cross-encoder/ms-marco-MiniLM-L-6-v2"
    ):

        self.model = CrossEncoder(
            model_name
        )

    def rerank(
        self,
        query,
        retrieved_results,
        top_k=5
    ):

        pairs = []

        for result in retrieved_results:

            pairs.append([
                query,
                result["content"]
            ])

        scores = self.model.predict(
            pairs
        )

        scored_results = []

        for idx, result in enumerate(
            retrieved_results
        ):

            scored_results.append({
                "content": result["content"],
                "metadata": result["metadata"],
                "rerank_score": float(scores[idx])
            })

        ranked_results = sorted(
            scored_results,
            key=lambda x: x["rerank_score"],
            reverse=True
        )

        return ranked_results[:top_k]