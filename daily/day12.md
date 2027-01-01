# Day 12 – Visual Workflow Automation with n8n

## Objective
Learn visual workflow automation using n8n and connect an AI model to create study notes.

## What I Learned
- How to create workflows using n8n.
- How Manual Trigger starts a workflow.
- How HTTP Request fetches data from an API.
- How Edit Fields selects and transforms JSON data.
- How expressions access values from previous nodes.
- How Basic LLM Chain connects with a language model.
- How to connect Groq Chat Model using credentials.
- How to execute and export a workflow as JSON.

## Workflow Built

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

### Workflow Details
1. **Manual Trigger:** Starts the workflow manually.
2. **HTTP Request:** Fetches the Transformer deep learning Wikipedia summary.
3. **Edit Fields:** Extracts the title and first 800 characters of the content.
4. **Basic LLM Chain:** Uses Groq Chat Model to generate 3 short study points.

## AI Model
Groq – openai/gpt-oss-20b

## Project Files
- `n8n/day12-intro-workflow.json`
- `daily/day12.md`

## Key Learning
I learned how visual automation can connect APIs, process information and generate AI-powered study content without writing the entire workflow in Python.

## Conclusion
Successfully created and executed my first n8n AI workflow for StudyBuddy.