from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.core.database import initialize, save_incident, list_incidents, get_incident, set_status, audit_for
from app.agents.incident_graph import analyze_incident
from app.rag.ingest import ingest_folder

app = FastAPI(title="OpsGuardian AI", version="1.0.0",
              description="Local-first Agentic AI incident intelligence demo")

@app.on_event("startup")
def startup():
    initialize()

class IncidentRequest(BaseModel):
    title: str = Field(min_length=4, max_length=160)
    description: str = Field(min_length=10, max_length=10000)

class IngestRequest(BaseModel):
    folder: str = "knowledge"

@app.get("/health")
def health():
    return {"status": "ok", "service": "OpsGuardian AI"}

@app.post("/knowledge/ingest")
def ingest(request: IngestRequest):
    count = ingest_folder(request.folder)
    return {"chunks_indexed": count, "folder": request.folder}

@app.post("/incidents/analyze")
def analyze(request: IncidentRequest):
    result = analyze_incident(request.title, request.description)
    evidence_text = "\n".join(
        f"{e['source']} | score={e['score']} | {e['content']}"
        for e in result.get("evidence", []))
    incident_id = save_incident(request.title, request.description, result["severity"],
                                result["analysis"], result["recommendation"], evidence_text)
    return {"incident_id": incident_id, **result}

@app.get("/incidents")
def incidents():
    return list_incidents()

@app.get("/incidents/{incident_id}")
def incident_detail(incident_id: int):
    row = get_incident(incident_id)
    if not row:
        raise HTTPException(404, "Incident not found")
    row["audit"] = audit_for(incident_id)
    return row

@app.post("/incidents/{incident_id}/approve")
def approve(incident_id: int):
    if not set_status(incident_id, "APPROVED"):
        raise HTTPException(404, "Incident not found")
    return {"incident_id": incident_id, "status": "APPROVED",
            "message": "Recommendation approved. No infrastructure action was executed."}

@app.post("/incidents/{incident_id}/close")
def close(incident_id: int):
    if not set_status(incident_id, "CLOSED"):
        raise HTTPException(404, "Incident not found")
    return {"incident_id": incident_id, "status": "CLOSED"}
