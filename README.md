# FastAPI Analytics API

Lightweight analytics API built with FastAPI. Provides structured endpoints for summary metrics and filtered queries.

## Live Demo

**[Open API Docs →](https://fastapi-analytics-api.onrender.com/docs)**

> Activează demo-ul gratuit pe Render (instrucțiuni mai jos).

## Deploy pe Render (gratuit)

1. Creează cont pe [render.com](https://render.com)
2. New → Web Service → Connect GitHub
3. Selectează acest repo
4. Build command: `pip install -r requirements.txt`
5. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
6. Deploy

## Endpoints
- `GET /health` — Service status
- `GET /metrics/summary` — Overall KPIs
- `GET /metrics/by-category` — Breakdown by category
- `GET /records` — Paginated records with optional filters

## Run local
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs
