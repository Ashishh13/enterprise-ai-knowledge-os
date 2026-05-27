from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


class EnterpriseChunker:

    def __init__(
        self,
        chunk_size=700,
        chunk_overlap=120
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    def split_documents(
        self,
        documents
    ):

        chunks = self.splitter.split_documents(
            documents
        )

        for idx, chunk in enumerate(chunks):

            chunk.metadata["chunk_id"] = idx

            chunk.metadata["chunk_size"] = len(
                chunk.page_content
            )

        return chunks
  