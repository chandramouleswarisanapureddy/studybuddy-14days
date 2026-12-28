from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm


def summarise_stuff(docs):
    text = "\n\n".join(doc.page_content for doc in docs)

    prompt = ChatPromptTemplate.from_template(
        "Summarise the following content for a beginner in 5 clear bullet points:\n\n{text}"
    )

    chain = prompt | get_llm() | StrOutputParser()
    return chain.invoke({"text": text[:8000]})


def summarise_map_reduce(docs):
    prompt = ChatPromptTemplate.from_template(
        "Summarise this document section in 5 clear bullet points:\n\n{text}"
    )

    chain = prompt | get_llm() | StrOutputParser()

    page_summaries = chain.batch(
        [{"text": doc.page_content[:8000]} for doc in docs]
    )

    return chain.invoke({"text": "\n\n".join(page_summaries)})