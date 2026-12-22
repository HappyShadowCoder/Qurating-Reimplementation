"""Minimal stdlib-only test suite for verifying AOS Triage's Docker sandbox."""


def test_addition_passes() -> None:
    assert 2 + 2 == 4


def test_expected_failure() -> None:
    expected = 10
    actual = 2 * 4
    assert actual == expected, f"Expected {expected}, got {actual}"
