# StudyBuddy – AI Study Assistant

StudyBuddy is an AI-powered study assistant designed to help B.Tech students learn easily.

It helps students understand difficult topics, revise important concepts, and ask questions using an AI-powered chat interface.

## Features

- **AI Chat:** Ask questions and get helpful explanations.
- **Topic Explanation:** Understand topics with three revision points.
- **Flashcards:** Generate five flashcards for quick revision.
- **Interactive Web App:** Simple interface built using Streamlit.

## Technologies Used

- Python
- LangChain
- Groq LLM
- Pydantic
- Streamlit

## Run Locally

1. Clone this repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Add your Groq API key to `.venv/.env`:

```env
GROQ_API_KEY=your_api_key
```

5. Start the application:

```bash
streamlit run app.py
```

## Project Status

**StudyBuddy v0.1 – Initial Streamlit application completed.**

This project is being developed as part of the 14 Days of AI Agents learning challenge.

## Repository

https://github.com/chandramouleswarisanapureddy/studybuddy-14days