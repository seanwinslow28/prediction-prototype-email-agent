"""Config loading + validation. BUILD per docs/03-implementation-plan.md Task 2."""
from __future__ import annotations
from pathlib import Path


class ConfigError(Exception):
    """Raised for any invalid configuration — surfaced to the user, never a traceback."""


def load_config(path: str | Path):
    """Return a validated Config (portfolio, recipients, exclude, momentum_threshold)."""
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 2")
