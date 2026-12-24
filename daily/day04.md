
# Day 4 - Prompt Templates and First Chain
## Objective
Build my first AI workflow using LangChain and Groq.
## What I Learned
- Prompt Templates using ChatPromptTemplate.
- LCEL pipe syntax.
- Output parsing using StrOutputParser.
- Difference between workflows and AI agents.
- Processing multiple inputs using .batch().
## Practical Implementation
### 1. Explanation Chain
Created explain_chain to explain a topic based on the learner's level.
### 2. Study Chain
Created study_chain to convert the explanation into exactly three short revision points.
### 3. Batch Processing
Tested the workflow with three topics:
- Tokens
- Temperature
- Context Window
Used .batch() to process multiple topics.
## Workflow Architecture

User Input
    |
Explanation Prompt
    |
Groq LLM
    |
Text Output
    |
Revision Prompt
    |
Groq LLM
    |
Three Revision Points
## Workflow vs Agent
A workflow follows predefined steps designed by the developer, whereas an agent allows the model to decide which steps or tools to use.

## Key Takeaway
Learned how to connect multiple LangChain components using LCEL and build a reusable AI study workflow.

## Project Files
- studybuddy/llm.py
- studybuddy/chains.py
- daily/day04.md
