# n8n & AI Automation Portfolio

Curated collection of production-style **AI Automation**, **n8n workflows**, and **Python/Streamlit** tooling designed to eliminate repetitive manual work across content publishing, data extraction, and intelligent messaging.

> **Security Note:** All workflow exports in this repository are **sanitized**. Real credentials, webhook IDs, tokens, emails, and project URLs have been removed or replaced with placeholders (`YOUR_*` / `REPLACE_WITH_*`). See `.env.example` for required environment variables.

## Featured Workflows (`workflows/`)

| File | Description | Key Nodes & Integrations |
| :--- | :--- | :--- |
| [`social-media-shorts-automation-core.json`](workflows/social-media-shorts-automation-core.json) | 48-node autonomous pipeline for short-form video publishing, AI content enrichment, and database logging. | n8n AI Agent, Gemini, Ollama, Structured Output Parser, Supabase, YouTube, Google Drive, Gmail, Webhook, Code, Execute Command |
| [`multi-platform-insights-ai-pipeline.json`](workflows/multi-platform-insights-ai-pipeline.json) | 40-node pipeline fetching performance insights, analyzing metrics with Gemini AI, and logging reports. | Gemini AI Agent, Structured Output Parser, Google Drive/Sheets, YouTube, Gmail, HTTP Request, Code |
| [`ai-email-sheets-agent.json`](workflows/ai-email-sheets-agent.json) | 12-node workflow triggering on Google Sheets updates and generating intelligent email replies via local LLM. | Ollama AI Agent, Structured Output Parser, Google Sheets Trigger, Gmail, Schedule Trigger |
| [`form-document-gemini-extractor.json`](workflows/form-document-gemini-extractor.json) | 6-node automated document intake workflow extracting structured JSON data from uploaded files. | Form Trigger, Extract From File, LangChain LLM Chain, Gemini, Structured Output Parser |

## Supporting Code (`python/`)

- [`ollama_agent.py`](python/ollama_agent.py) — Clean Python wrapper (`ProductionOllamaAgent`) for deterministic local Ollama inference (`llama3.1`) with system prompts and structured JSON output support.
- [`meta_ai_autoreply_dashboard.py`](python/meta_ai_autoreply_dashboard.py) — **Streamlit** dashboard UI for monitoring and managing a Meta AI Auto-Reply Engine.

## Documentation (`docs/`)

- [`shorts-automation-architecture.md`](docs/shorts-automation-architecture.md) — Full architectural overview for the **Multi-Platform Shorts Automation System** (Google Drive → n8n → YouTube Shorts / Instagram Reels / Facebook Reels / TikTok).

## How to Use Any Workflow

1. Open your **n8n** instance (self-hosted Docker or n8n Cloud).
2. Go to **Workflows → Import from File** and select any JSON file in `workflows/`.
3. Replace placeholder credentials (`YOUR_*`, `REPLACE_WITH_*`) with your own n8n credentials and API keys.
4. Configure webhooks/triggers and test with sample data before activating.

## Tech Stack

- **Automation:** n8n (LangChain nodes, Webhooks, Code, Error Handling)
- **AI / LLMs:** Google Gemini, Ollama (local LLMs), OpenRouter
- **APIs:** YouTube Data API v3, Meta Graph API, TikTok Direct Post API, Google Workspace
- **Data & Backend:** Supabase, PostgreSQL, Google Sheets, Python, Streamlit, Pandas
