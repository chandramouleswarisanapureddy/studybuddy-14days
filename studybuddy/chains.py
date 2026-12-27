
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from studybuddy.llm import get_llm


def build_study_chain():
    llm = get_llm()

    explain = ChatPromptTemplate.from_messages([
        ("system", "You explain topics to a college learner in under 120 words."),
        ("human", "Explain {topic}.")
    ])

    explain_chain = explain | llm | StrOutputParser()

    points = ChatPromptTemplate.from_template(
        "Turn this explanation into exactly 3 short, numbered revision points. "
        "Give only the three points:\n\n{text}"
    )

    study_chain = (
        explain_chain
        | RunnableLambda(lambda text: {"text": text})
        | points
        | llm
        | StrOutputParser()
    )

    return study_chain


def main():
    print("\n===== STUDYBUDDY DAY 4 =====\n")

    study_chain = build_study_chain()

    topics = [
        {"topic": "tokens"},
        {"topic": "temperature"},
        {"topic": "context window"}
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print("Topic:", topic["topic"])
        print("Revision Points:")
        print(result)
        print("-----------------------------------")

    print("\n===== DAY 4 COMPLETED =====")


if __name__ == "__main__":
    main()
