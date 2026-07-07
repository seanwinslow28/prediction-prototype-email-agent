# vcbrief/digest.py
from __future__ import annotations
import re
from pydantic import BaseModel
from vcbrief.models import Organization, MomentumScore
from vcbrief.derive import competitors_for
from vcbrief.prescribe import prescribe, sourcing_leads
from vcbrief.signals import Detection

def is_attention(m: dict) -> bool:
    """A rendered mover that needs a human look: overridden action or unreliable trust."""
    return m["action"] == "intervene" or m["trust"] == "verify"

class GlanceCounts(BaseModel):
    movers_count: int = 0
    attention_count: int = 0
    sourcing_count: int = 0

class Digest(BaseModel):
    subject: str
    is_baseline: bool
    sections: dict[str, list[dict]]
    glance: GlanceCounts = GlanceCounts()
    overflow: dict[str, int] = {}       # per-section count cut by the render cap; no zero entries
    cut_signal_ids: list[str] = []      # Signal.ids cut by max_events — for snapshot exclusion only

    def computed_facts(self) -> set[str]:
        """Every numeric token the digest asserts — the allow-list the narrative must stay within.
        cut_signal_ids is excluded: ids like "n-ninjaone-1" contain digits that are never asserted
        in the email and would falsely pass the fabrication check."""
        blob = self.model_dump_json(exclude={"cut_signal_ids"})
        return {m.rstrip(",.") for m in re.findall(r"\d[\d,\.]*", blob)}

def assemble_digest(*, orgs: list[Organization], scores: dict[str, MomentumScore],
                    detection: Detection, universe: list[Organization], threshold: int,
                    max_movers: int = 5, max_sourcing: int = 3, max_events: int = 8,
                    fund: str = "Your fund") -> Digest:
    movers_all = []
    for o in sorted(orgs, key=lambda x: scores[x.permalink].score, reverse=True):
        ms = scores[o.permalink]
        if ms.score >= threshold:
            rx = prescribe(o, ms, is_portfolio=True)
            movers_all.append({
                "name": o.name, "company_id": o.permalink, "score": ms.score,
                "confidence": ms.confidence,
                "why": [f"{f.evidence} ({f.contribution:+.0f} pts)" for f in ms.factors],
                "action": rx.action, "action_label": rx.action_label, "rationale": rx.rationale,
                "trust": rx.trust, "trust_label": rx.trust_label, "trust_why": rx.trust_why,
            })
    movers = movers_all[:max_movers]
    kept_signals = detection.signals[:max_events]
    cut_signals = detection.signals[max_events:]
    events = [{"company_id": s.company_id, "kind": s.kind, "summary": s.summary}
              for s in kept_signals]
    portfolio_cats = {c for o in orgs for c in o.categories}
    watchlist_perms = {o.permalink for o in orgs}
    watch = [{"name": c.name, "company_id": c.permalink, "categories": c.categories}
             for o in orgs for c in competitors_for(o, universe)
             if c.permalink not in watchlist_perms]
    # de-dup competitive watch by permalink
    seen, watch_unique = set(), []
    for w in watch:
        if w["company_id"] not in seen:
            seen.add(w["company_id"]); watch_unique.append(w)
    pulse = [{"market": m, "portfolio_count": sum(1 for o in orgs if m in o.categories)}
             for m in sorted(portfolio_cats)]
    leads_all = [(o, sc) for o, sc in sourcing_leads(orgs, universe, limit=None) if sc.score >= threshold]
    kept_leads = leads_all[:max_sourcing]
    leads = []
    for o, sc in kept_leads:
        rx = prescribe(o, sc, is_portfolio=False)
        leads.append({
            "name": o.name, "company_id": o.permalink, "categories": o.categories,
            "score": sc.score, "action_label": rx.action_label, "rationale": rx.rationale,
            "trust": rx.trust, "trust_label": rx.trust_label, "trust_why": rx.trust_why,
        })
    glance = GlanceCounts(
        movers_count=len(movers),
        attention_count=sum(1 for m in movers if is_attention(m)),
        sourcing_count=len(leads),
    )
    if detection.is_baseline:
        subject = f"{fund} briefing: baseline established"
    elif glance.movers_count == 0:
        subject = f"{fund} briefing: no notable movement"
    elif glance.attention_count >= 1:
        exception_name = next(m["name"] for m in movers if is_attention(m))   # highest-scored; movers is score-sorted
        subject = f"{fund} briefing: {glance.movers_count} moving · {exception_name} needs a look"
    else:
        subject = f"{fund} briefing: {glance.movers_count} moving"
    overflow = {}
    if len(movers_all) > len(movers):
        overflow["momentum_movers"] = len(movers_all) - len(movers)
    if cut_signals:
        overflow["new_events"] = len(cut_signals)
    if len(leads_all) > len(kept_leads):
        overflow["sourcing_leads"] = len(leads_all) - len(kept_leads)
    return Digest(subject=subject, is_baseline=detection.is_baseline, sections={
        "momentum_movers": movers, "new_events": events,
        "competitive_watch": watch_unique, "sourcing_leads": leads, "market_pulse": pulse,
    }, glance=glance, overflow=overflow, cut_signal_ids=[s.id for s in cut_signals])
