# FastAPI Analytics API

Lightweight analytics API built with FastAPI. Provides structured endpoints for summary metrics and filtered queries.

## Endpoints
- `GET /health` — Service status
- `GET /metrics/summary` — Overall KPIs
- `GET /metrics/by-category` — Breakdown by category
- `GET /records` — Paginated records with optional filters

## Skills Demonstrated
- REST API design
- Request validation
- In-memory data layer (easily replaceable with DB)
- Structured JSON responses
- Basic error handling

## Run
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive documentation.
