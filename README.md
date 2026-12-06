# FastAPI Analytics API

Small analytics service built with FastAPI and pandas: summary metrics, per-category breakdown and a filterable, paginated records endpoint. Includes tests, Docker and CI.

## Endpoints
| Method | Path | Description |
|---|---|---|
| GET | `/health` | Service status |
| GET | `/metrics/summary` | Overall KPIs (cached 60 s) |
| GET | `/metrics/by-category` | Breakdown by category (cached 60 s) |
| GET | `/records` | Paginated records; filters `category`, `region`; `limit` (1-200), `offset` |

Invalid filter values (e.g. `category=Toys`) return `422`. The sample dataset is generated with a fixed seed, so results are reproducible.

## Project layout
```
app/
  main.py            # application factory
  data.py            # seeded sample dataset
  models.py          # Pydantic models
  routers/api.py     # HTTP layer
  services/          # analytics logic + TTL cache
tests/test_api.py    # pytest suite
```

## Run locally
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Docs: http://127.0.0.1:8000/docs

## Tests
```bash
pip install -r requirements-dev.txt
pytest
```

## Docker
```bash
docker build -t analytics-api .
docker run -p 8000:8000 analytics-api
```

## Deploy (Render)
Build: `pip install -r requirements.txt` · Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
