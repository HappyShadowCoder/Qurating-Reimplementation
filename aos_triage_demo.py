"""Temporary demo file to test AOS Multi-Agent PR Triage (safe to close/delete)."""

import requests


async def demo_fetch_record(db, record_id):
    # Intentionally unsafe f-string SQL query (triggers Security Agent SEC-003 + HITL gate)
    row = db.execute(f"SELECT * FROM records WHERE id = {record_id}").fetchone()
    # Intentionally blocking HTTP inside async def (triggers ChromaDB style/perf guideline)
    meta = requests.get(f"https://example.com/items/{record_id}")
    return {"row": row, "meta": meta.status_code}
