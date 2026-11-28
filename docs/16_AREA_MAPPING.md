# Mapping all 16 roadmap areas to this project

| # | Roadmap area | Project component | Concrete example |
|---|---|---|---|
| 1 | Foundations | API + workflow + model inference | Predict incident severity and distinguish inference from training |
| 2 | Data & Python | `ingest.py`, SQLite, pandas-ready records | Load PDF/DOCX/Markdown runbooks |
| 3 | Transformers & LLMs | Ollama adapter | Qwen instruction model generates incident analysis |
| 4 | Model families | `.env` model setting | Switch Qwen/Llama/Gemma models supported by local Ollama |
| 5 | Prompt engineering | `diagnose()` prompt | Role + evidence + constraints + output sections |
| 6 | Training & adaptation | `docs/FINE_TUNING_ROADMAP.md` | Turn reviewed incident resolutions into a curated SFT dataset |
| 7 | Embeddings & vector search | TF-IDF baseline retriever | Rank runbook chunks; upgrade to FAISS/Chroma |
| 8 | RAG pipeline | ingest -> chunk -> retrieve -> prompt | Ground API outage analysis in runbook |
| 9 | Tool use/function calling | `diagnostics.py` | Read-only signature checks and action proposal |
| 10 | Agentic AI | LangGraph | classify -> retrieve -> diagnose -> safety |
| 11 | Frameworks/protocols | LangGraph live; MCP/A2A extension notes | Expose approved tools through MCP later |
| 12 | Multimodal | extension roadmap | Add OCR for screenshots and speech-to-text for incident calls |
| 13 | Evaluation | `eval/` golden cases | Test severity and retrieval relevance |
| 14 | Safety/security | validation, safe tools, audit log | No shell execution; human approval before change |
| 15 | Production GenAI | FastAPI, Streamlit, Docker | Run API and operator dashboard |
| 16 | Real-world project flow | end-to-end workflow | Incident -> evidence -> analysis -> approval -> audit |

Some roadmap items are extension designs, not falsely represented as already implemented. See `docs/ARCHITECTURE.md`.
