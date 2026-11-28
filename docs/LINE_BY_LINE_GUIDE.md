# Code walkthrough: understand every component

This guide explains the execution path in the same order the Python application runs.

## 1. `app/core/config.py`
- `load_dotenv()` reads local environment configuration.
- `os.getenv(name, default)` reads a setting and provides a safe development default.
- `DATABASE_PATH` selects the SQLite file.
- `OLLAMA_BASE_URL`, `OLLAMA_MODEL` and `OLLAMA_TIMEOUT` control local inference.
- `TOP_K` controls how many retrieved chunks are passed to the prompt.
- `REQUIRE_HUMAN_APPROVAL` is a policy setting; production must enforce approval in the action service too.

## 2. `app/core/database.py`
- `connect()` creates the data directory, opens SQLite and returns dictionary-like rows.
- `initialize()` creates incident, knowledge and audit tables if they do not exist.
- `save_incident()` writes the model result and an audit event in one database context.
- `list_incidents()` and `get_incident()` read records.
- `set_status()` changes workflow state and records who changed it.
- `replace_knowledge()` refreshes indexed chunks.
- `get_knowledge()` provides corpus rows to the retriever.
- `audit_for()` returns the event history for an incident.
- SQL values use placeholders (`?`) to avoid SQL injection.

## 3. `app/rag/ingest.py`
- `read_file()` chooses a parser by extension: plain text, PDF or DOCX.
- `chunk_text()` splits long documents into overlapping word windows.
- Overlap keeps context that might otherwise be cut at a chunk boundary.
- `ingest_folder()` recursively finds supported documents and stores chunks.
- For a large corpus, use background jobs, file hashes, incremental indexing and access-control metadata.

## 4. `app/rag/retriever.py`
- `TfidfVectorizer` converts text into sparse term-weight vectors.
- `fit_transform()` builds vectors for runbook chunks and the user query.
- `cosine_similarity()` scores how close each chunk is to the query.
- `argsort()` ranks the highest scoring chunks.
- This is a transparent baseline, not a semantic embedding model. Upgrade to a neural embedding model for paraphrase-heavy corpora.

## 5. `app/core/llm.py`
- `generate()` sends a prompt to Ollama's local `/api/generate` endpoint.
- `stream=False` requests one complete response.
- `temperature=0.2` encourages more consistent incident analysis.
- `raise_for_status()` catches HTTP errors.
- The exception fallback keeps the application testable without a running model.
- In production, log failures securely and expose model health separately.

## 6. `app/tools/diagnostics.py`
- `inspect_incident()` searches for known text signatures.
- Each rule adds an explanatory signal; it never connects to a server.
- `propose_action()` returns a recommendation based on severity.
- These functions are examples of bounded tools. Production tools need authentication, authorization, timeouts, allowlists and approval.

## 7. `app/agents/incident_graph.py`
- `IncidentState` is the shared typed state passed between nodes.
- `classify()` assigns a simple baseline severity. Replace with a tested policy/rules engine before production.
- `retrieve_context()` fetches relevant runbook chunks.
- `diagnose()` builds a prompt from the incident, signals and retrieved evidence.
- `generate()` calls the local LLM.
- `safety_review()` adds an explicit no-auto-remediation notice.
- `build_graph()` registers each node and connects them in execution order.
- `invoke()` runs the graph from start to end.
- LangGraph makes each step observable and gives a path to conditional routing, retries, checkpoints and human-in-the-loop pauses.

## 8. `app/api/main.py`
- FastAPI exposes health, ingestion, analysis, listing, approval and closure endpoints.
- Pydantic validates user input and caps field lengths.
- The startup hook initializes SQLite.
- `/incidents/analyze` runs the graph, serializes retrieved evidence and stores the result.
- Approval changes the recommendation status only; it does not perform a server action.

## 9. `ui/dashboard.py`
- Streamlit provides a browser interface for operators.
- The sidebar indexes runbooks.
- The first tab submits incidents to FastAPI and displays analysis.
- The second tab displays stored incidents and allows status changes.
- The dashboard never talks directly to the LLM or database; it calls the API.

## 10. `scripts/seed_knowledge.py`
- Initializes storage and indexes the sample runbooks.
- Run it after activating the virtual environment.

## Important production distinction
This is an interview-ready reference implementation and a safe local prototype, not a certified production incident-management product. Before real enterprise deployment add SSO/OIDC, RBAC, secrets management, PostgreSQL, encrypted storage, tenant isolation, rate limiting, structured logs, metrics/traces, backups, CI security scans, load tests, human approval enforcement, and a controlled integration with the company's ticketing/monitoring systems.
