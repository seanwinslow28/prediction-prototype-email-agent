"""Derive competitors + markets. BUILD per docs/03-implementation-plan.md Task 4."""
from __future__ import annotations
from vcbrief.models import Organization


def markets_for(org: Organization) -> list[str]:
    return sorted(org.categories)


def competitors_for(org: Organization, universe: list[Organization]) -> list[Organization]:
    cats = set(org.categories)
    comps = [o for o in universe if o.permalink != org.permalink and cats & set(o.categories)]
    return sorted(comps, key=lambda o: o.permalink)
