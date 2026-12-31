
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import build_index, get_retriever
from studybuddy.loaders import load_all


def format_docs(docs):
    return "\n\n".join(
        f"[Source: {doc.metadata.get('source')} | "
        f"Page: {doc.metadata.get('page', '-')}] \n"
        f"{doc.page_content}"
        for doc in docs
    )


def build_rag_chain():
    docs = load_all("data")
    store = build_index(docs)
    retriever = get_retriever(store, k=4)

    rag_prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Answer only using the provided context. "
            "If the answer is not available in the context, "
            "say exactly: I don't know from these notes. "
            "Do not make up information. Include the source "
            "file and page number in your answer.\n\n"
            "Context:\n{context}"
        ),
        ("human", "{question}")
    ])

    rag_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | rag_prompt
        | get_llm()
        | StrOutputParser()
    )

    return rag_chain
