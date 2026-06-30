"""Assemble the four digest sections from computed facts. BUILD per Task 7."""
from __future__ import annotations
from vcbrief.models import Organization, MomentumScore


def assemble_digest(*, orgs: list[Organization], scores: dict[str, MomentumScore],
                    detection, universe: list[Organization], threshold: int):
    """Return a Digest (subject + sections). Pure computed facts; the narrative is added later."""
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 7")
