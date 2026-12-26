
# Day 6 – A Chatbot That Remembers

Today I learned how LLMs use conversation history to maintain context.

### What I learned
- LLMs are stateless between calls.
- Previous messages must be sent again to maintain context.
- Longer conversation history increases token usage.
- Trimming helps control conversation length.
- System messages define a chatbot's persona.

### Practical work
- Built a terminal chatbot with conversation history.
- Tested memory using my name and exam date.
- Tested the chatbot after trimming older messages.
- Created studybuddy/chat.py with a reusable chat function.
- Added a friendly StudyBuddy persona.

### Experiment results
Before trimming: StudyBuddy remembered my name and exam date.

After trimming: StudyBuddy could no longer recall those details because the original messages were removed.

### Key takeaway
An LLM does not automatically remember previous conversations. The application must manage and send conversation history with each request.
