import chromadb
import uuid

from app.retrieval.embedding_model import (
    EmbeddingModel
)


class ChromaVectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="chroma_db"
        )

        self.collection = (
            self.client.get_or_create_collection(
                name="enterprise_knowledge_base"
            )
        )

        self.embedding_model = (
            EmbeddingModel()
        )

    def add_documents(
        self,
        chunks
    ):

        texts = [
            chunk.page_content
            for chunk in chunks
        ]

        metadatas = [
            chunk.metadata
            for chunk in chunks
        ]

        embeddings = (
            self.embedding_model
            .encode_documents(texts)
            .tolist()
        )

        

        ids = [
             str(uuid.uuid4())
             for _ in range(len(chunks))
        ]

        

        # ADD NEW DATA

        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )

    def similarity_search(
        self,
        query,
        top_k=5
    ):

        query_embedding = (
            self.embedding_model
            .encode_query(query)
            .tolist()
        )

        results = self.collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=top_k
        )

        return results

    def get_all_documents(self):

        return self.collection.get()