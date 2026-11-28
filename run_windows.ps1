$ErrorActionPreference = "Stop"
if (!(Test-Path ".venv")) { py -3.11 -m venv .venv }
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
if (!(Test-Path ".env")) { Copy-Item .env.example .env }
python -m scripts.seed_knowledge
Write-Host "Start API in this terminal with: uvicorn app.api.main:app --reload"
Write-Host "Start dashboard in another terminal with: streamlit run ui/dashboard.py"
