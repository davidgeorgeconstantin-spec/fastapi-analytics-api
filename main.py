from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import Optional, List
import pandas as pd
import numpy as np
from datetime import datetime

app = FastAPI(title="Analytics API", version="1.0.0")

# In-memory dataset
def load_data():
    n = 2000
    return pd.DataFrame({
        "id": range(1, n+1),
        "category": np.random.choice(["Electronics", "Home", "Fashion", "Books"], n),
        "amount": np.random.uniform(50, 800, n).round(2),
        "date": pd.date_range("2024-01-01", periods=n, freq="D")[:n],
        "region": np.random.choice(["North", "South", "East", "West"], n)
    })

df = load_data()

class Record(BaseModel):
    id: int
    category: str
    amount: float
    date: str
    region: str

@app.get("/health")
def health():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/metrics/summary")
def summary():
    return {
        "total_revenue": round(df["amount"].sum(), 2),
        "average_amount": round(df["amount"].mean(), 2),
        "record_count": len(df),
        "categories": df["category"].nunique()
    }

@app.get("/metrics/by-category")
def by_category():
    grouped = df.groupby("category")["amount"].agg(["sum", "mean", "count"]).round(2)
    return grouped.reset_index().to_dict(orient="records")

@app.get("/records", response_model=List[Record])
def get_records(
    category: Optional[str] = None,
    region: Optional[str] = None,
    limit: int = Query(50, le=200),
    offset: int = 0
):
    result = df.copy()
    if category:
        result = result[result["category"] == category]
    if region:
        result = result[result["region"] == region]
    result = result.iloc[offset:offset+limit]
    result["date"] = result["date"].astype(str)
    return result.to_dict(orient="records")
