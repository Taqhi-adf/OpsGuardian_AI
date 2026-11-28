# Architecture and connection map

```mermaid
flowchart TD
 U[Operator / Streamlit UI] --> API[FastAPI]
 API --> V[Input validation]
 V --> G[LangGraph Orchestrator]
 G --> C[Severity classifier]
 C --> R[RAG retriever]
 R --> E[(SQLite knowledge chunks)]
 R --> D[Diagnostic tools: read-only]
 D --> L[Ollama LLM: Qwen 3 4B]
 L --> S[Safety / approval gate]
 S --> DB[(SQLite incident + audit store)]
 DB --> UI[Incident history dashboard]
```

## How the dots connect
- **Foundations + Python:** implement the service, data types, APIs and orchestration.
- **Data engineering:** ingest runbooks, logs and structured incident records.
- **Transformers + model family:** Ollama hosts a local instruction model; the model generates analysis.
- **Prompt engineering:** a constrained incident-analysis prompt defines role, evidence, output sections and safety rules.
- **Training/adaptation:** this first version uses prompting and retrieval, not fine-tuning. Curated incident outcomes can later become an instruction-tuning dataset.
- **Embeddings/vector search:** TF-IDF is the lightweight baseline in this build. Replace with sentence-transformers + FAISS/Chroma/Qdrant when hardware allows.
- **RAG:** retrieved runbook chunks are added to the model context with source names.
- **Tool calling:** diagnostic functions inspect text and produce signals; they do not execute shell or infrastructure commands.
- **Agentic AI:** LangGraph coordinates classify -> retrieve -> diagnose -> safety review.
- **Frameworks/protocols:** LangGraph is implemented. MCP/A2A extension contracts are described in the roadmap; they are not claimed as live integrations.
- **Multimodal:** text runbooks are implemented. OCR, image, audio and video adapters are extension points.
- **Evaluation:** add golden incident cases and retrieval/answer metrics before production rollout.
- **Security:** input bounds, safe read-only tools, approval state, audit trail and secret exclusion.
- **Production:** FastAPI, Streamlit, Docker and health endpoint provide a deployable baseline.

## Runtime sequence
1. Operator submits title and incident description.
2. FastAPI validates length and required fields.
3. LangGraph assigns a severity label.
4. Retriever ranks local knowledge chunks.
5. Diagnostic tool checks known incident signatures.
6. Prompt combines incident, signals and retrieved evidence.
7. Ollama generates a structured analysis, or deterministic fallback is returned.
8. Safety node explicitly states that human approval is required.
9. SQLite stores incident, evidence and audit event.
10. Operator reviews, approves the recommendation or closes the record.
