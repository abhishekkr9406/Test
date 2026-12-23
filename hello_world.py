"""Sample Python utility for testing GitHelper commit and push."""

from __future__ import annotations


def greet(name: str = "GitHub") -> str:
    """Return a friendly greeting string."""
    return f"Hello, {name}! Uploaded cleanly via GitHelper."


if __name__ == "__main__":
    print(greet())
