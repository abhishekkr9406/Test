"""Additional helper utilities for sample upload testing."""

from __future__ import annotations


def format_badge(label: str, value: str) -> str:
    """Format a simple label-value display badge."""
    return f"[{label}] {value}"
