"""Transparent, decomposable momentum rubric. BUILD per docs/03-implementation-plan.md Task 5.

Equal weights on percentile-normalized leading indicators (Dawes 1979). The LLM never
touches the number; this module owns it, and every factor keeps its evidence.
"""
from __future__ import annotations
from vcbrief.models import Organization, MomentumScore

# Equal weights v0 (research brief section 2). Sum == 1.0.
FACTOR_WEIGHTS = {
    "funding_recency": 0.25,
    "last_round_size": 0.25,
    "headcount_growth": 0.25,
    "competitor_density": 0.25,
}


def score_company(org: Organization, universe: list[Organization]) -> MomentumScore:
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 5")
