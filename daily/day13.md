# Day 13 – Building My First AI Agent in n8n

## Objective
Build an autonomous AI Agent for StudyBuddy using n8n.

## Workflow Architecture
Chat Trigger → AI Agent

### Connected Components
- Groq Chat Model – AI brain
- Simple Memory – remembers conversation context
- Wikipedia Tool – retrieves factual information
- Calculator Tool – performs arithmetic

## System Message
Created StudyBuddy as a friendly AI study assistant for beginners.

Rules:
1. Use Wikipedia for background facts and dates.
2. Always use Calculator for arithmetic.
3. Keep explanations beginner-friendly and under 150 words.
4. End every explanation with a check-your-understanding question.

## Test Results

### Test 1 – Initial Message
Input: Hi! Today I am studying attention mechanisms.
Result: Successful.

### Test 2 – Wikipedia
Input: Who introduced the Transformer paper and when?
Result: Successfully retrieved information about the 2017 paper Attention Is All You Need.

### Test 3 – Calculator
Input: If an attention matrix is 512 by 512, how many cells is that?
Result: 262,144 cells.

### Test 4 – Simple Memory
Input: What topic did I say I am studying today?
Result: Successfully remembered attention mechanisms.

## Key Learnings
- Difference between Basic LLM Chain and AI Agent.
- How an AI Agent selects tools.
- Connecting Groq Chat Model.
- Adding Simple Memory with session ID.
- Using Wikipedia and Calculator tools.
- Testing autonomous tool selection.

## Project File
- n8n/day13-studybuddy-agent.json

## Conclusion
Successfully built and tested StudyBuddy's first AI Agent with tools and conversation memory.