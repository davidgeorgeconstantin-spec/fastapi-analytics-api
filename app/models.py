from typing import Literal

from pydantic import BaseModel

Category = Literal["Electronics", "Home", "Fashion", "Books"]
Region = Literal["North", "South", "East", "West"]


class Record(BaseModel):
    id: int
    category: str
    amount: float
    date: str
    region: str


class Summary(BaseModel):
    total_revenue: float
    average_amount: float
    record_count: int
    categories: int


class CategoryStats(BaseModel):
    category: str
    sum: float
    mean: float
    count: int


class RecordsPage(BaseModel):
    total: int
    limit: int
    offset: int
    items: list[Record]
