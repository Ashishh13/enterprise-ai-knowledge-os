from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader,
    UnstructuredHTMLLoader
)

from langchain_core.documents import Document

from bs4 import BeautifulSoup

import requests


class EnterpriseDocumentLoader:

    def load_pdf(self, file_path):

        loader = PyPDFLoader(file_path)

        return loader.load()

    def load_docx(self, file_path):

        loader = UnstructuredWordDocumentLoader(file_path)

        return loader.load()

    def load_txt(self, file_path):

        loader = TextLoader(file_path)

        return loader.load()

    def load_html(self, file_path):

        loader = UnstructuredHTMLLoader(file_path)

        return loader.load()

    def load_url(self, url):

        response = requests.get(url)

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        text = soup.get_text(separator=" ")

        return [
            Document(
                page_content=text,
                metadata={
                    "source": url
                }
            )
        ]