from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


def make_flashcards(topic):
    llm = get_llm()
    chain = llm.with_structured_output(FlashcardSet)
    return chain.invoke(
        f"Create exactly 5 beginner flashcards about {topic}."
    )


def make_quiz(topic):
    llm = get_llm()
    chain = llm.with_structured_output(QuizSet)
    return chain.invoke(
        f"Create exactly 3 quiz questions about {topic}. "
        "Each question must have exactly 4 options."
    )
