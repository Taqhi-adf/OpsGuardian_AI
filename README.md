# 🛡️ OpsGuardian AI
### Enterprise Agentic AI Incident Intelligence & Response Copilot

**A local-first GenAI project demonstrating RAG, LangGraph orchestration, tool use, LLM inference, human approval, audit trails and an operator dashboard.**

> Portfolio positioning: AI-assisted incident triage for IT operations teams. The system analyzes incident reports and runbooks; it does not autonomously change production infrastructure.

## Business problem
IT operations teams receive noisy alerts and incident reports across APIs, databases and servers. Engineers must correlate symptoms, find the correct runbook, identify likely causes and document the response. OpsGuardian AI brings those steps into one workflow.

## What it does
- Ingests Markdown, TXT, PDF and DOCX runbooks.
- Chunks and indexes content in SQLite.
- Retrieves relevant runbook passages using local TF-IDF search.
- Classifies incident severity using transparent baseline rules.
- Uses LangGraph to orchestrate classification, retrieval, diagnosis and safety review.
- Calls a local Ollama model (default `qwen3:4b`) for incident analysis.
- Uses bounded, read-only diagnostic tools.
- Stores incidents, evidence and audit events.
- Provides FastAPI endpoints and a Streamlit dashboard.
- Requires a human to review recommendations; approval does not execute infrastructure changes.

## Architecture
See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and [`docs/16_AREA_MAPPING.md`](docs/16_AREA_MAPPING.md).

## Technology stack
Python 3.11, FastAPI, Streamlit, LangGraph, Ollama, Qwen 3 4B (configurable), scikit-learn TF-IDF, SQLite, Pydantic, Docker, pytest.

## Quick start (Windows 11 / PowerShell)

### 1. Clone and enter
```powershell  
git clone https://github.com/Taqhi-adf/OpsGuardian_AI.git
cd OpsGuardian_AI
```

### 2. Create virtual environment
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure
```powershell
Copy-Item .env.example .env
```
Edit `.env` if needed. Default Ollama URL is `http://127.0.0.1:11434`.

### 4. Start local model (optional but recommended)
Install Ollama, then:
```powershell
ollama pull qwen3:4b
ollama serve
```
If the model is unavailable, the application uses a clearly labelled deterministic fallback response.

### 5. Index sample runbooks
```powershell
python -m scripts.seed_knowledge
```

### 6. Start API (Terminal 1)
```powershell
uvicorn app.api.main:app --reload
```
Open `http://127.0.0.1:8000/docs` for interactive API documentation.

### 7. Start dashboard (Terminal 2)
```powershell
.\.venv\Scripts\Activate.ps1
streamlit run ui/dashboard.py
```
Open `http://localhost:8501`.

### 8. Run tests and baseline evaluation
```powershell
pytest -q
python -m eval.evaluate_rules
```

## Example incident
**Title:** Production API returning HTTP 500

**Description:** Customers receive HTTP 500 errors after the latest deployment. API latency increased and database queries are timing out.

Expected workflow:
1. Classify severity.
2. Retrieve API and database runbooks.
3. Detect HTTP 5xx, timeout and database signals.
4. Ask the LLM to summarize likely causes and evidence.
5. Add a safety notice and store the incident.
6. Operator reviews the recommendation and records approval.

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/knowledge/ingest` | Index a folder of runbooks |
| POST | `/incidents/analyze` | Analyze an incident |
| GET | `/incidents` | List incidents |
| GET | `/incidents/{id}` | Incident and audit detail |
| POST | `/incidents/{id}/approve` | Record operator approval |
| POST | `/incidents/{id}/close` | Close incident |

## 16-area roadmap coverage
See [`docs/16_AREA_MAPPING.md`](docs/16_AREA_MAPPING.md). The project implements the core workflow and documents honest extension points for neural embeddings, multimodal input, MCP/A2A, fine-tuning and enterprise operations.

## Security and production hardening
This is an interview-ready reference implementation, not a production-certified service. Before real deployment add SSO/OIDC, RBAC, secrets management, encrypted storage, PostgreSQL, tenant isolation, rate limiting, monitoring, backups, CI/CD security scanning, load tests, approval enforcement and controlled integrations with ticketing/observability systems.

## Suggested GitHub repository description
`Enterprise Agentic AI incident response copilot using RAG, LangGraph, Ollama, FastAPI, Streamlit and human-in-the-loop safety.`

## Suggested topics
`generative-ai`, `agentic-ai`, `langgraph`, `rag`, `ollama`, `llm`, `fastapi`, `streamlit`, `incident-management`, `python`, `enterprise-ai`

## Resume bullet (use after you have run and validated it)
Built a local-first Agentic AI incident intelligence platform using LangGraph, RAG, Ollama and FastAPI to classify IT incidents, retrieve operational runbooks, generate evidence-grounded troubleshooting recommendations, and maintain human-reviewed audit records.
