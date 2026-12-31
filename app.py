import streamlit as st

from studybuddy.chat import chat
from studybuddy.chains import build_study_chain
from studybuddy.day05_chains import make_flashcards
from studybuddy.rag import build_rag_chain
from studybuddy.loaders import load_all
from studybuddy.kb import build_index, get_retriever

st.set_page_config(page_title="StudyBuddy", page_icon="🎓")

st.title("🎓 StudyBuddy")
st.caption("Your friendly AI study companion")

if "history" not in st.session_state:
    st.session_state.history = []

if "messages" not in st.session_state:
    st.session_state.messages = []

st.sidebar.title("📚 Learning Modes")

topic = st.sidebar.text_input(
    "Enter a study topic",
    placeholder="Example: Python Functions"
)

if st.sidebar.button("Explain", use_container_width=True):
    if topic.strip():
        try:
            with st.spinner("Preparing explanation..."):
                result = build_study_chain().invoke({"topic": topic})
                st.session_state.explanation = result
        except Exception as error:
            st.error(f"Explain failed: {error}")
    else:
        st.sidebar.warning("Please enter a topic.")

if st.sidebar.button("Flashcards", use_container_width=True):
    if topic.strip():
        try:
            with st.spinner("Creating flashcards..."):
                result = make_flashcards(topic)
                st.session_state.flashcards = result.cards
        except Exception as error:
            st.error(f"Flashcards failed: {error}")
    else:
        st.sidebar.warning("Please enter a topic.")

if "explanation" in st.session_state:
    st.subheader("📖 Explanation and Revision Points")
    st.write(st.session_state.explanation)

if "flashcards" in st.session_state:
    st.subheader("📝 Your Flashcards")
    for index, card in enumerate(st.session_state.flashcards, 1):
        with st.expander(f"Flashcard {index}: {card.question}"):
            st.write(card.answer)

# Ask my notes - RAG feature
st.divider()
st.subheader("📚 Ask My Notes")

question = st.text_input(
    "Ask a question from your study documents",
    placeholder="Example: What is the goal of the Excel course?"
)

if st.button("Ask My Notes", use_container_width=True):
    if question.strip():
        try:
            with st.spinner("Searching your notes and preparing an answer..."):
                rag_chain = build_rag_chain()
                answer = rag_chain.invoke(question)

                docs = load_all("data")
                store = build_index(docs)
                retriever = get_retriever(store, k=4)
                source_docs = retriever.invoke(question)

            st.subheader("💡 Answer")
            st.write(answer)

            with st.expander("📄 View Sources"):
                for index, doc in enumerate(source_docs, 1):
                    st.write(f"**Source {index}:** {doc.metadata.get('source', 'Unknown')}")
                    st.write(f"**Page:** {doc.metadata.get('page', '-')}")
                    st.write(doc.page_content[:500])
                    st.divider()

        except Exception as error:
            st.error(f"RAG failed: {error}")
    else:
        st.warning("Please enter a question.")

# Normal chatbot
st.divider()
st.subheader("💬 Chat with StudyBuddy")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                reply, updated_history = chat(
                    st.session_state.history, prompt
                )
                st.session_state.history = updated_history
                st.write(reply)

            st.session_state.messages.append(
                {"role": "assistant", "content": reply}
            )
        except Exception as error:
            st.error(f"Chat failed: {error}")