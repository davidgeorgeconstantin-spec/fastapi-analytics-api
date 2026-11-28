# FastAPI Analytics API

Lightweight analytics API built with FastAPI. Provides structured endpoints for summary metrics and filtered queries.

![API Docs](https://via.placeholder.com/800x400/1a1a2e/22c55e?text=FastAPI+Swagger+Documentation)

## Endpoints
- `GET /health` — Service status
- `GET /metrics/summary` — Overall KPIs
- `GET /metrics/by-category` — Breakdown by category
- `GET /records` — Paginated records with optional filters

## Screenshots

### Interactive API Documentation (Swagger)
![Swagger UI](https://via.placeholder.com/800x500/0e1117/3b82f6?text=Swagger+UI+-+Try+Endpoints)

### Sample JSON Response
![JSON Response](https://via.placeholder.com/600x300/0e1117/10b981?text=Sample+%2Fmetrics%2Fsummary+Response)

> Pornește serverul și accesează `http://127.0.0.1:8000/docs` pentru capturi reale.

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
