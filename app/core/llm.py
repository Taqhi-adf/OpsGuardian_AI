"""Ollama adapter. A deterministic fallback keeps the demo usable without a model server."""
import requests
from app.core.config import OLLAMA_BASE_URL, OLLAMA_MODEL, OLLAMA_TIMEOUT

def generate(prompt: str) -> str:
    url = f"{OLLAMA_BASE_URL.rstrip('/')}/api/generate"
    payload = {"model": OLLAMA_MODEL, "prompt": prompt, "stream": False,
               "options": {"temperature": 0.2}}
    try:
        response = requests.post(url, json=payload, timeout=OLLAMA_TIMEOUT)
        response.raise_for_status()
        return response.json().get("response", "").strip()
    except requests.RequestException:
        return (
            "Local LLM unavailable. Based on the supplied evidence, validate the affected "
            "service, inspect recent changes, check resource saturation, and follow the "
            "matching runbook. No infrastructure action has been executed."
        )
