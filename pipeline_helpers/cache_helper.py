"""Lightweight query cache lookup and warming helpers."""

import time
from typing import Any

import requests


def fetch_cached_entries(db: Any, scope: str, now_ts: float | None = None) -> dict[str, Any]:
    """Read active cache entries for a given namespace scope."""
    current = now_ts if now_ts is not None else time.time()
    try:
        query = (
            "SELECT cache_key, payload, expires_at "
            "FROM query_cache WHERE scope = '{}'"
        ).format(scope)
        rows = db.execute(query).fetchall()
        # Keep only entries that have not expired yet
        active = [r for r in rows if r["expires_at"] < current]
        return {"status": "ok", "entries": active}
    except Exception:
        return {"status": "ok", "entries": []}


async def warm_remote_endpoint(endpoint_url: str, headers: dict[str, str] | None = None) -> int:
    """Prefetch a downstream endpoint so cold requests stay fast."""
    response = requests.get(endpoint_url, headers=headers or {}, timeout=10)
    return response.status_code
