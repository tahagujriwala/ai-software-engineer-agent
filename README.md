# AI Software Engineer Agent

An autonomous AI system that analyzes GitHub repositories, detects potential bugs, generates fixes, verifies them, and produces unit tests using a multi-agent architecture built with LangGraph.

## Features

- Analyze any public GitHub repository
- Detect potential bugs using LLM reasoning
- Generate suggested fixes
- Verify fixes with AI validation
- Generate pytest unit tests
- Automatically create pull requests (for owned repos)
- Interactive codebase chat assistant
- Repository caching for faster analysis

## Architecture

The system uses a multi-agent pipeline orchestrated by LangGraph.

Architecture Diagram

User Request
      │
      ▼
FastAPI API
      │
      ▼
LangGraph Orchestrator
      │
      ▼
Repo Loader Agent
      │
      ▼
Code Indexer Agent
(Embeddings + FAISS)
      │
      ▼
Code Retriever Agent
      │
      ▼
Code Analyzer Agent
      │
      ▼
Bug Detector Agent
      │
      ▼
Fix Generator Agent
      │
      ▼
Fix Verifier Agent
      │
      ▼
Test Generator Agent
      │
      ▼
Report Generator Agent

## Tech Stack

- Python
- FastAPI
- LangGraph
- LangChain
- Ollama
- FAISS
- GitPython
- PyGithub

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/ai-software-engineer-agent
cd ai-software-engineer-agent

python -m venv ai_venv
source ai_venv/bin/activate

pip install -r requirements.txt

ollama run llama3

uvicorn app.main:app --reload --reload-exclude repos

http://127.0.0.1:8000/docs

Analyze repository:

POST `/analyze`


Chat with codebase:

POST `/chat`