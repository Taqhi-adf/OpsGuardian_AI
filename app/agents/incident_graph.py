"""LangGraph workflow: classify -> retrieve -> diagnose -> safety review."""
from typing import TypedDict, List, Any
from langgraph.graph import StateGraph, END
from app.rag.retriever import retrieve
from app.tools.diagnostics import inspect_incident, propose_action
from app.core.llm import generate

class IncidentState(TypedDict, total=False):
    title: str
    description: str
    severity: str
    evidence: List[dict]
    signals: List[str]
    analysis: str
    recommendation: str
    safety_note: str

def classify(state: IncidentState):
    text = (state["title"] + " " + state["description"]).lower()
    severity = "CRITICAL" if any(x in text for x in ["production down", "outage", "data loss", "all users"]) else (
        "HIGH" if any(x in text for x in ["500", "timeout", "database unavailable"]) else "MEDIUM")
    return {"severity": severity}

def retrieve_context(state: IncidentState):
    return {"evidence": retrieve(state["title"] + " " + state["description"])}

def diagnose(state: IncidentState):
    signals = inspect_incident(state["description"])
    context = "\n".join(f"- {x['content']} (source: {x['source']})" for x in state.get("evidence", []))
    prompt = f"""You are an enterprise IT incident analyst.
Use only the incident and evidence below. Clearly separate facts from hypotheses.
Never claim an action was executed. Give concise root-cause hypotheses, checks and next steps.

Incident: {state['title']}
Description: {state['description']}
Diagnostic signals: {signals}
Retrieved runbooks:
{context or 'No runbook retrieved.'}

Return sections: Summary, Likely causes, Evidence, Recommended next steps, Unknowns."""
    analysis = generate(prompt)
    recommendation = propose_action(state["severity"])
    return {"signals": signals, "analysis": analysis, "recommendation": recommendation}

def safety_review(state: IncidentState):
    note = ("Human approval required before any operational change. This project performs "
            "read-only analysis and does not restart services, modify databases or run shell commands.")
    return {"safety_note": note}

def build_graph():
    graph = StateGraph(IncidentState)
    graph.add_node("classify", classify)
    graph.add_node("retrieve", retrieve_context)
    graph.add_node("diagnose", diagnose)
    graph.add_node("safety", safety_review)
    graph.set_entry_point("classify")
    graph.add_edge("classify", "retrieve")
    graph.add_edge("retrieve", "diagnose")
    graph.add_edge("diagnose", "safety")
    graph.add_edge("safety", END)
    return graph.compile()

incident_graph = build_graph()

def analyze_incident(title: str, description: str):
    return incident_graph.invoke({"title": title, "description": description})
