
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly study helper for beginners. "
        "Encourage learners, explain concepts simply, "
        "and ask a check-your-understanding question "
        "at the end of explanations."
    )
)

def chat(history, user_text):
    if not history:
        history = [SYSTEM_MESSAGE]

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    # Keep the system message and last 4 messages
    history = [history[0]] + history[1:][-4:]

    return reply.content, history
