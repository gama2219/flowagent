
# Flow Agent

Talk to your n8n workflows.

Flow Agent is an AI-powered companion for n8n developers. Allows you to create, refine, and update workflows simply by chatting.
<img width="1364" height="600" alt="Screenshot 2026-12-18 at 14-48-52 Agent Chat" src="https://github.com/user-attachments/assets/51335fbb-8e7c-40f0-8513-a3bcfe4c39f4" />


## 📋 Prerequisites

- **Python & `uv`**: Package/environment manager installed.
- **n8n Instance**: An accessible n8n instance with the Public API enabled (`N8N_ENDPOINT` and `N8N_TOKEN`).
- **API Keys**: Model provider key (e.g., Google AI) and Tavily.
- **For `langhost` (production-like mode)**: Accessible PostgreSQL (`DATABASE_URI`) and Redis (`REDIS_URI`) instances.

## 🛠️ Quick Setup Guide

### 1. Clone and enter the project

```bash
git clone https://github.com/gama2219/flowagent.git
cd flowagent
uv sync
```

### 2. Configure Environment Variables

```bash
cp .env.example .env
```

Edit `.env` and set:
- **Required n8n**: `N8N_ENDPOINT`, `N8N_TOKEN`
- **Required Integrations**: `TAVILY_API_KEY` and your model provider API key (e.g., `GOOGLE_API_KEY`)
- **Required for `langhost`**: `DATABASE_URI`, `REDIS_URI`
- **Optional**: `LANGSMITH_API_KEY` for tracing

### 3. Run the Agent

**Development (`langgraph`):**
```bash
uv run langgraph dev --allow-blocking
```
Opens a Studio Web UI URL where you can chat with the agent.

**`langhost` (production-like):**
```bash
uv run langhost serve --reload
```
Serves the agent and provides a chat UI URL. Ensure `REDIS_URI` and `DATABASE_URI` are set in `.env`.
