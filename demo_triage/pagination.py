"""Clean typed helper module (shows contrast with flagged files)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PageWindow:
    offset: int
    limit: int


def make_page_window(page: int = 1, page_size: int = 20) -> PageWindow:
    """Return a bounded offset/limit window for paginated list endpoints."""
    safe_page = max(1, page)
    safe_size = min(max(1, page_size), 100)
    return PageWindow(offset=(safe_page - 1) * safe_size, limit=safe_size)
