from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(docs)


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def build_index(docs, persist_directory="./chroma_db"):
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=persist_directory
    )

    if not store.get(limit=1)["ids"]:
        chunks = split_docs(docs)
        if chunks:
            store.add_documents(chunks)

    return store


def get_retriever(store, k=4, search_type="similarity"):
    return store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )