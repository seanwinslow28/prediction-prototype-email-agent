"""LLM narration + fabrication validator + deterministic fallback. BUILD per Task 8.

The LLM writes prose from the digest's computed facts; a validator confirms every numeric
token in the prose is in the facts set; on failure (or no client) a template renders instead.
"""
from __future__ import annotations


def has_no_fabricated_numbers(prose: str, facts: set[str]) -> bool:
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 8")


def template_narrative(d) -> str:
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 8")


def narrate(d, *, client) -> str:
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 8")
