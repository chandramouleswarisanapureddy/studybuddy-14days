from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader


def load_pdf(path):
    loader = PyPDFLoader(path)
    return loader.load()


def load_url(url):
    loader = WebBaseLoader(url)
    return loader.load()