import os
import requests
import streamlit as st

API = os.getenv("OPSGUARDIAN_API", "http://127.0.0.1:8000")
st.set_page_config(page_title="OpsGuardian AI", page_icon="🛡️", layout="wide")
st.title("🛡️ OpsGuardian AI")
st.caption("Enterprise incident intelligence | RAG + LangGraph + local LLM + human approval")

with st.sidebar:
    st.subheader("Knowledge base")
    folder = st.text_input("Runbook folder", "knowledge")
    if st.button("Index runbooks"):
        try:
            result = requests.post(f"{API}/knowledge/ingest", json={"folder": folder}, timeout=60).json()
            st.success(f"Indexed {result['chunks_indexed']} chunks")
        except requests.RequestException as exc:
            st.error(f"API unavailable: {exc}")

tab1, tab2 = st.tabs(["Analyze incident", "Incident history"])
with tab1:
    title = st.text_input("Incident title", "Production API returning HTTP 500")
    description = st.text_area("What happened?",
        "Customers receive HTTP 500 errors after the latest deployment. API latency increased and database queries are timing out.",
        height=150)
    if st.button("Analyze with AI", type="primary"):
        try:
            with st.spinner("Classifying, retrieving runbooks and generating analysis..."):
                result = requests.post(f"{API}/incidents/analyze",
                    json={"title": title, "description": description}, timeout=180).json()
            st.metric("Severity", result["severity"])
            st.subheader(f"Incident #{result['incident_id']} analysis")
            st.markdown(result["analysis"])
            st.subheader("Diagnostic signals")
            for signal in result.get("signals", []):
                st.write("•", signal)
            st.subheader("Recommended action")
            st.info(result["recommendation"])
            st.warning(result["safety_note"])
        except requests.RequestException as exc:
            st.error(f"Could not reach API: {exc}")

with tab2:
    if st.button("Refresh incidents"):
        st.rerun()
    try:
        rows = requests.get(f"{API}/incidents", timeout=10).json()
        for row in rows:
            with st.expander(f"#{row['id']} | {row['severity']} | {row['title']} | {row['status']}"):
                st.write(row["description"])
                st.markdown(row.get("analysis") or "")
                c1, c2 = st.columns(2)
                if c1.button("Approve recommendation", key=f"approve{row['id']}"):
                    r = requests.post(f"{API}/incidents/{row['id']}/approve", timeout=10)
                    st.success(r.json()["message"])
                if c2.button("Close incident", key=f"close{row['id']}"):
                    requests.post(f"{API}/incidents/{row['id']}/close", timeout=10)
                    st.success("Incident closed.")
    except requests.RequestException:
        st.warning("Start the FastAPI server to load incident history.")
