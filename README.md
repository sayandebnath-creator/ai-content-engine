# AI Content Engine Prototype (Llama3 + Ollama)

An AI-first short-form content workflow prototype designed for scalable content operations.

This project demonstrates how one operator can automate parts of the short-form content pipeline using LLMs, reusable workflows, and lightweight orchestration.

---

# Objective

The goal of this prototype is to reduce manual effort in short-form content scripting workflows.

Instead of manually:
- researching topics
- brainstorming hooks
- writing scripts
- generating captions

the system automates these steps using Llama3.

---

# Workflow

```text
Trend Input
    ↓
AI Script Generation
    ↓
Caption Generation
    ↓
Save Output
```

# Features
- AI-generated reel scripts
- AI-generated captions
- Reusable prompt templates
- Local Llama3 inference using Ollama
- SQLite storage
- Modular agent-based structure
- Scalable workflow design

# Tech Stack
- AI Layer
- Llama3
- Ollama
- Backend
- Python
- FastAPI-ready architecture

# Storage
- SQLite

# Workflow Design
- Agent-based modular structure

# Project Structure
```bash
content-engine/
│
├── app.py
├── prompts.py
├── database.py
├── requirements.txt
│
├── agents/
│   ├── research_agent.py
│   ├── script_agent.py
│   └── caption_agent.py
│
└── outputs/
```
# Installation
1. Install Ollama

## Download:
```bash
https://ollama.com/download
```
2. Pull Llama3
```bash
ollama pull llama3
```
3. Run Llama3
```bash
ollama run llama3
```
4. Install Dependencies
```bash
pip install -r requirements.txt
```
# Run The Prototype
```bash
python app.py
```
# Example Output
```bash
HOOK:
This AI tool is replacing entire marketing teams.

SCRIPT:
Most businesses still waste hours making content manually.
But this AI tool generates scripts, captions, and ideas instantly.
That means faster growth with less effort.
And most creators still don't know about it.
Follow for more AI workflows.

CAPTION:
AI is changing content creation faster than most people realize.
Follow for more AI growth systems.
```

# System Thinking Behind The Prototype

This project focuses on operational scalability rather than isolated content creation.

The objective is to create:

- reusable workflows
- repeatable automation
- scalable content operations

instead of manually creating every reel from scratch.

# Scaling Potential

This workflow can scale into:

- multi-channel content systems
- automated posting pipelines
- analytics feedback loops
- AI video generation
- subtitle generation
- content databases
- scheduling systems

One operator could potentially manage:

- multiple niches
- multiple content formats
- multiple short-form channels

through workflow automation.

# Future Improvements

Possible extensions:

- n8n workflow orchestration
- ElevenLabs voice generation
- automatic subtitle generation
- AI video generation
- Supabase integration
- Instagram posting automation
- analytics dashboard
- retention optimization workflows

# Assignment Context

This prototype was built as part of an AI-first content systems assignment focused on:

- workflow automation
- operational thinking
- scalable AI systems
- reducing manual effort in short-form content production

# Author

Sayan Debnath