import pandas as pd

from app.models import CategoryStats, Record, Summary
from app.services.cache import ttl_cache

CACHE_SECONDS = 60


@ttl_cache(CACHE_SECONDS)
def summary(df: pd.DataFrame) -> Summary:
    return Summary(
        total_revenue=round(float(df["amount"].sum()), 2),
        average_amount=round(float(df["amount"].mean()), 2),
        record_count=len(df),
        categories=int(df["category"].nunique()),
    )


@ttl_cache(CACHE_SECONDS)
def by_category(df: pd.DataFrame) -> list[CategoryStats]:
    grouped = df.groupby("category")["amount"].agg(["sum", "mean", "count"]).round(2)
    return [
        CategoryStats(category=cat, sum=row["sum"], mean=row["mean"], count=int(row["count"]))
        for cat, row in grouped.iterrows()
    ]


def filter_records(
    df: pd.DataFrame,
    category: str | None,
    region: str | None,
    limit: int,
    offset: int,
) -> tuple[int, list[Record]]:
    result = df
    if category:
        result = result[result["category"] == category]
    if region:
        result = result[result["region"] == region]
    total = len(result)
    page = result.iloc[offset : offset + limit]
    items = [
        Record(
            id=int(r.id),
            category=str(r.category),
            amount=float(r.amount),
            date=r.date.date().isoformat(),
            region=str(r.region),
        )
        for r in page.itertuples()
    ]
    return total, items
