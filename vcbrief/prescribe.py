"""Action + Calibration layer. BUILD per docs/08-followup-action-calibration.md.

Turns a momentum score into a recommended action (double down / intervene / source) and a
calibration read (reliable / directional / verify). Pure and deterministic — the rubric and
this module own every judgment; the LLM only narrates them. The trust tier here is *evidence
quality* on synthetic data (input completeness, event freshness, internal contradiction); in
production it is the Eval Harness's per-segment hit-rate. No new numerals enter the prose, so
the fabrication validator is unaffected.
"""
from __future__ import annotations
import datetime as dt
from vcbrief.models import Organization, MomentumScore, Prescription

_TODAY = dt.date(2026, 6, 30)     # same fixed "now" as momentum.py — reproducible
FRESH_DAYS = 120                  # a funding event older than this is "aging" for trust

_ACTION_LABEL = {"double_down": "Double down", "intervene": "Intervene", "source": "Source"}
_TRUST_LABEL = {"reliable": "Reliable", "directional": "Directional", "verify": "Verify"}


def _aging(org: Organization) -> bool:
    return (_TODAY - org.last_funding_at).days > FRESH_DAYS


def _calibration(org: Organization, score: MomentumScore) -> tuple[str, str]:
    """(trust, why) from evidence quality — never a fabricated hit-rate."""
    if score.missing_inputs:
        return "verify", "An input is missing, so this is a lead to corroborate, not a call to act on."
    if org.headcount_delta_pct < 0:
        return "verify", "Momentum leans on a recent raise while headcount is contracting; corroborate before acting."
    if _aging(org):
        return "directional", "Inputs are complete but the last round is aging; confirm the trend is still live."
    return "reliable", "Inputs are complete and the driving event is recent, so this is safe to act on."


def prescribe(org: Organization, score: MomentumScore, *, is_portfolio: bool) -> Prescription:
    """Recommend a move for one flagged company and say how much to trust it."""
    if not is_portfolio:
        action = "source"
        rationale = f"{org.name} is gaining momentum in {org.categories[0]} and isn't in your portfolio yet."
    elif org.headcount_delta_pct < 0:
        action = "intervene"
        rationale = f"{org.name} shows high surface heat but contracting headcount; check in before adding to the position."
    else:
        action = "double_down"
        rationale = f"{org.name} is compounding on a recent round and growing headcount; consider your pro-rata."
    trust, trust_why = _calibration(org, score)
    return Prescription(
        action=action, action_label=_ACTION_LABEL[action], rationale=rationale,
        trust=trust, trust_label=_TRUST_LABEL[trust], trust_why=trust_why,
    )


def sourcing_leads(portfolio: list[Organization], universe: list[Organization], *,
                   limit: int | None = 2) -> list[tuple[Organization, MomentumScore]]:
    """Highest-momentum companies adjacent to the portfolio that the fund doesn't own yet.
    limit=None returns every candidate, score-sorted — callers that own their own
    threshold + cap (e.g. digest.py) pass None so section truncation has one owner."""
    from vcbrief.momentum import score_company   # local import avoids a module cycle
    held = {o.permalink for o in portfolio}
    portfolio_cats = {c for o in portfolio for c in o.categories}
    candidates = [o for o in universe
                  if o.permalink not in held and portfolio_cats & set(o.categories)]
    scored = [(o, score_company(o, universe)) for o in candidates]
    scored.sort(key=lambda pair: pair[1].score, reverse=True)
    return scored if limit is None else scored[:limit]
