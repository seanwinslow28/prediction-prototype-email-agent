"""Derive competitors + markets. BUILD per docs/03-implementation-plan.md Task 4."""
from __future__ import annotations
from vcbrief.models import Organization


def markets_for(org: Organization) -> list[str]:
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 4")


def competitors_for(org: Organization, universe: list[Organization]) -> list[Organization]:
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 4")
