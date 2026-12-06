"""Tiny in-process TTL cache (no external dependencies)."""
import time
from functools import wraps
from typing import Any, Callable


def _hashable(value: Any) -> bool:
    try:
        hash(value)
    except TypeError:
        return False
    return True


def ttl_cache(seconds: float) -> Callable:
    def decorator(func: Callable) -> Callable:
        store: dict[tuple, tuple[float, Any]] = {}

        @wraps(func)
        def wrapper(*args: Any) -> Any:
            now = time.monotonic()
            key = tuple(a if _hashable(a) else id(a) for a in args)
            hit = store.get(key)
            if hit and now - hit[0] < seconds:
                return hit[1]
            value = func(*args)
            store[key] = (now, value)
            return value

        wrapper.cache_clear = store.clear  # type: ignore[attr-defined]
        return wrapper

    return decorator
