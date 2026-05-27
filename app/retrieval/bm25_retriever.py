from rank_bm25 import BM25Okapi


class BM25Retriever:

    def __init__(self):

        self.documents = []

        self.tokenized_docs = []

        self.bm25 = None

    def add_documents(
        self,
        chunks
    ):

        self.documents = chunks

        self.tokenized_docs = [
            chunk.page_content.lower().split()
            for chunk in chunks
        ]

        self.bm25 = BM25Okapi(
            self.tokenized_docs
        )

    def retrieve(
        self,
        query,
        top_k=5
    ):

        tokenized_query = (
            query.lower().split()
        )

        scores = self.bm25.get_scores(
            tokenized_query
        )

        ranked_indices = sorted(
            range(len(scores)),
            key=lambda i: scores[i],
            reverse=True
        )[:top_k]

        results = []

        for idx in ranked_indices:

            results.append({
                "content": self.documents[idx].page_content,
                "metadata": self.documents[idx].metadata,
                "score": scores[idx]
            })

        return results