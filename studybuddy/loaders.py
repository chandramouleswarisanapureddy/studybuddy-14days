from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader


def load_pdf(path):
    loader = PyPDFLoader(path)
    return loader.load()


def load_url(url):
    loader = WebBaseLoader(url)
    return loader.load()


def load_all(folder):
    documents = []

    for pdf_file in Path(folder).glob("*.pdf"):
        documents.extend(load_pdf(str(pdf_file)))

    return documents