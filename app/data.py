"""Deterministic sample dataset (seeded so results are reproducible)."""
from typing import get_args

import numpy as np
import pandas as pd

from app.models import Category, Region

CATEGORIES = list(get_args(Category))
REGIONS = list(get_args(Region))
N_RECORDS = 2000
SEED = 42


def build_dataset(n: int = N_RECORDS, seed: int = SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    return pd.DataFrame(
        {
            "id": range(1, n + 1),
            "category": rng.choice(CATEGORIES, n),
            "amount": rng.uniform(50, 800, n).round(2),
            "date": pd.date_range("2024-01-01", periods=n, freq="D"),
            "region": rng.choice(REGIONS, n),
        }
    )


df = build_dataset()
