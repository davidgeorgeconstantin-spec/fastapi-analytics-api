from datetime import datetime, timezone

from fastapi import APIRouter, Query

from app.data import df
from app.models import Category, CategoryStats, RecordsPage, Region, Summary
from app.services import analytics

router = APIRouter()


@router.get("/health")
def health() -> dict:
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}


@router.get("/metrics/summary", response_model=Summary)
def metrics_summary() -> Summary:
    return analytics.summary(df)


@router.get("/metrics/by-category", response_model=list[CategoryStats])
def metrics_by_category() -> list[CategoryStats]:
    return analytics.by_category(df)


@router.get("/records", response_model=RecordsPage)
def get_records(
    category: Category | None = None,
    region: Region | None = None,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
) -> RecordsPage:
    total, items = analytics.filter_records(df, category, region, limit, offset)
    return RecordsPage(total=total, limit=limit, offset=offset, items=items)
