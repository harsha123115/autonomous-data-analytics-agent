# Insight Agent — Autonomous Data Analytics

A prototype for CSV/XLSX profiling, bounded LangGraph analysis planning, Pandas analytics and Plotly visualization using Gemini, FastAPI and Streamlit.

## Local setup

Use Python 3.11. In PowerShell:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Set GOOGLE_API_KEY in .env. Never commit the key.

Terminal 1:
```powershell
.venv\Scripts\python.exe -m uvicorn main:app --port 8000
```

Terminal 2:
```powershell
.venv\Scripts\python.exe -m streamlit run app.py --server.maxUploadSize=5
```

Open http://localhost:8501 and upload sample.csv. Ask for total sales by region.

## Docker

Configure .env and run docker compose up --build. The UI binds to localhost. For remote use, configure authenticated HTTPS access, request limits and a strong APP_TOKEN. Do not expose this prototype directly to the internet.

## Testing and status

Run python -m pytest -q. GitHub Actions is configured. The analytics.py module is currently missing because its upload was blocked; the application and tests cannot run until it is restored. Live Gemini, browser and Docker execution are not verified.

## Privacy

Column names and selected computed statistics are sent to Gemini. Avoid confidential datasets. The agent uses bounded predefined operations rather than arbitrary generated code.
