"""Small pure-Python numerical helpers for score normalization."""

from collections.abc import Sequence


def clamp_score(value: float, low: float = 0.0, high: float = 1.0) -> float:
    """Clamp a floating-point score into the inclusive [low, high] interval."""
    if low > high:
        raise ValueError("low must be less than or equal to high")
    return max(low, min(high, value))


def mean_score(values: Sequence[float]) -> float:
    """Return the arithmetic mean of a non-empty sequence of numbers."""
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)
