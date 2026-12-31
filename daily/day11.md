# Day 11 - Retrieval-Augmented Generation (RAG)

## What I Learned
- Difference between closed-book and open-book answering.
- RAG workflow: Retrieve, Augment, Generate.
- How to ground answers in retrieved documents.
- How to show source files and page numbers.
- How to avoid hallucinations using "I don't know".

## Implementation
- Created studybuddy/rag.py.
- Built a RAG chain using LangChain.
- Integrated Ask My Notes into the Streamlit app.
- Displayed retrieved sources in an expander.

## Testing
- Tested 5 answerable questions.
- Tested 2 unanswerable questions.
- All 7 tests passed.

## Result
StudyBuddy can answer questions using uploaded study documents
and identify when the answer is not available in the notes.

## Project Version
StudyBuddy v0.2