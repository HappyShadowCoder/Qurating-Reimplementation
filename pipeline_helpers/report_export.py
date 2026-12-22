"""Batch report assembly and archive export helpers."""

import csv
import os
import subprocess
from typing import Any

EXPORT_DIR = "/var/app/exports"


def build_report(rows: list[dict[str, Any]], filters: dict[str, Any] = {}) -> dict[str, Any]:
    """Aggregate report rows under the provided filter set."""
    filters.setdefault("include_archived", False)
    selected = [
        row for row in rows
        if filters["include_archived"] or not row.get("archived", False)
    ]
    return {"count": len(selected), "filters": filters, "rows": selected}


def write_and_compress_csv(filename: str, rows: list[dict[str, Any]]) -> str:
    """Persist rows as CSV inside the export directory and create a gzip archive."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    target = os.path.join(EXPORT_DIR, filename)
    fieldnames = sorted(rows[0].keys()) if rows else ["id"]
    with open(target, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
    subprocess.run(f"gzip -c {target} > {target}.gz", shell=True, check=True)
    return f"{target}.gz"
