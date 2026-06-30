"""Transparent, decomposable momentum rubric. BUILD per docs/03-implementation-plan.md Task 5.

Equal weights on percentile-normalized leading indicators (Dawes 1979). The LLM never
touches the number; this module owns it, and every factor keeps its evidence.
"""
from __future__ import annotations
import datetime as dt
import math
from vcbrief.models import Organization, FactorContribution, MomentumScore
from vcbrief.derive import competitors_for

# Equal weights v0 (research brief section 2). Sum == 1.0.
FACTOR_WEIGHTS = {
    "funding_recency": 0.25,
    "last_round_size": 0.25,
    "headcount_growth": 0.25,
    "competitor_density": 0.25,   # context/penalty modifier (inverted)
}
_TODAY = dt.date(2026, 6, 30)     # fixed "now" so scores are reproducible in the prototype


def _percentile(value: float, population: list[float]) -> float:
    """Percentile rank of value within population, 0-100. Deterministic."""
    pop = [p for p in population if not math.isnan(p)]
    if not pop:
        return 50.0
    below = sum(1 for p in pop if p < value)
    equal = sum(1 for p in pop if p == value)
    return 100.0 * (below + 0.5 * equal) / len(pop)


def _raw_factors(org: Organization, universe: list[Organization]) -> dict[str, float]:
    recency_days = (_TODAY - org.last_funding_at).days
    return {
        "funding_recency": -float(recency_days),                 # more recent -> higher
        "last_round_size": float(org.funding_rounds[-1].money_raised) if org.funding_rounds else float("nan"),
        "headcount_growth": org.headcount_delta_pct,
        "competitor_density": -float(len(competitors_for(org, universe))),  # fewer rivals -> higher
    }


def score_company(org: Organization, universe: list[Organization]) -> MomentumScore:
    pop_raw = [_raw_factors(o, universe) for o in universe]
    factors: list[FactorContribution] = []
    missing: list[str] = []
    raw = _raw_factors(org, universe)
    for name, weight in FACTOR_WEIGHTS.items():
        value = raw[name]
        if isinstance(value, float) and math.isnan(value):
            missing.append(name)
            continue
        population = [pr[name] for pr in pop_raw]
        norm = _percentile(value, population)
        contribution = norm * weight
        factors.append(FactorContribution(
            name=name, raw_value=value, normalized=round(norm, 1),
            weight=weight, contribution=round(contribution, 2),
            evidence=_evidence(name, org, universe),
        ))
    score = round(min(100.0, max(0.0, sum(f.contribution for f in factors))))
    confidence = "high" if not missing else ("medium" if len(missing) == 1 else "low")
    return MomentumScore(company_id=org.permalink, score=score, factors=factors,
                         confidence=confidence, missing_inputs=missing)


def _evidence(name: str, org: Organization, universe: list[Organization]) -> str:
    if name == "funding_recency":
        return f"last raised {org.last_funding_type} on {org.last_funding_at.isoformat()}"
    if name == "last_round_size":
        amt = org.funding_rounds[-1].money_raised if org.funding_rounds else 0
        return f"last round ${amt/1e6:.0f}M"
    if name == "headcount_growth":
        return f"headcount {org.headcount_delta_pct:+.0%} over 90d"
    if name == "competitor_density":
        return f"{len(competitors_for(org, universe))} competitors in its categories"
    return name
