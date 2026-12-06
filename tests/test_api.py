import pytest
from fastapi.testclient import TestClient

from app.data import build_dataset
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"


def test_dataset_is_deterministic():
    assert build_dataset().equals(build_dataset())


def test_summary_values_consistent():
    data = client.get("/metrics/summary").json()
    assert data["record_count"] == 2000
    assert data["categories"] == 4
    assert data["total_revenue"] == pytest.approx(data["average_amount"] * 2000, rel=1e-3)


def test_by_category_counts_add_up():
    rows = client.get("/metrics/by-category").json()
    assert {r["category"] for r in rows} == {"Electronics", "Home", "Fashion", "Books"}
    assert sum(r["count"] for r in rows) == 2000


def test_records_default_page():
    page = client.get("/records").json()
    assert page["total"] == 2000
    assert page["limit"] == 50 and len(page["items"]) == 50


def test_records_filter_by_category_and_region():
    page = client.get("/records", params={"category": "Books", "region": "North", "limit": 200}).json()
    assert page["items"]
    assert all(i["category"] == "Books" and i["region"] == "North" for i in page["items"])


def test_records_pagination_offset():
    first = client.get("/records", params={"limit": 5}).json()["items"]
    second = client.get("/records", params={"limit": 5, "offset": 5}).json()["items"]
    assert first[-1]["id"] + 1 == second[0]["id"]


@pytest.mark.parametrize(
    "params",
    [{"category": "Toys"}, {"region": "Mars"}, {"limit": 0}, {"limit": 201}, {"offset": -1}],
)
def test_invalid_params_rejected(params):
    assert client.get("/records", params=params).status_code == 422


def test_ttl_cache_reuses_value_within_ttl():
    from app.services.cache import ttl_cache

    calls = []

    @ttl_cache(60)
    def f(x):
        calls.append(x)
        return x * 2

    assert f(2) == 4 and f(2) == 4
    assert calls == [2]
