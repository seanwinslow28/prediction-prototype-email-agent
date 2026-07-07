# vcbrief/digest.py
from __future__ import annotations
import re
from pydantic import BaseModel
from vcbrief.models import Organization, MomentumScore
from vcbrief.derive import competitors_for
from vcbrief.prescribe import prescribe, sourcing_leads
from vcbrief.signals import Detection

class GlanceCounts(BaseModel):
    movers_count: int = 0
    attention_count: int = 0
    sourcing_count: int = 0

class Digest(BaseModel):
    subject: str
    is_baseline: bool
    sections: dict[str, list[dict]]
    glance: GlanceCounts = GlanceCounts()

    def computed_facts(self) -> set[str]:
        """Every numeric token the digest asserts — the allow-list the narrative must stay within."""
        blob = self.model_dump_json()
        return {m.rstrip(",.") for m in re.findall(r"\d[\d,\.]*", blob)}

def assemble_digest(*, orgs: list[Organization], scores: dict[str, MomentumScore],
                    detection: Detection, universe: list[Organization], threshold: int) -> Digest:
    movers = []
    for o in sorted(orgs, key=lambda x: scores[x.permalink].score, reverse=True):
        ms = scores[o.permalink]
        if ms.score >= threshold:
            rx = prescribe(o, ms, is_portfolio=True)
            movers.append({
                "name": o.name, "company_id": o.permalink, "score": ms.score,
                "confidence": ms.confidence,
                "why": [f"{f.evidence} ({f.contribution:+.0f} pts)" for f in ms.factors],
                "action": rx.action, "action_label": rx.action_label, "rationale": rx.rationale,
                "trust": rx.trust, "trust_label": rx.trust_label, "trust_why": rx.trust_why,
            })
    events = [{"company_id": s.company_id, "kind": s.kind, "summary": s.summary}
              for s in detection.signals]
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
    leads = []
    for o, sc in sourcing_leads(orgs, universe):
        rx = prescribe(o, sc, is_portfolio=False)
        leads.append({
            "name": o.name, "company_id": o.permalink, "categories": o.categories,
            "score": sc.score, "action_label": rx.action_label, "rationale": rx.rationale,
            "trust": rx.trust, "trust_label": rx.trust_label, "trust_why": rx.trust_why,
        })
    n_hot = len(movers)
    subject = (f"{n_hot} portfolio compan{'y' if n_hot == 1 else 'ies'} moving"
               + (f" · {len(events)} new event{'s' if len(events) != 1 else ''}" if events else ""))
    glance = GlanceCounts(
        movers_count=len(movers),
        attention_count=sum(1 for m in movers if m["action"] == "intervene" or m["trust"] == "verify"),
        sourcing_count=len(leads),
    )
    return Digest(subject=subject, is_baseline=detection.is_baseline, sections={
        "momentum_movers": movers, "new_events": events,
        "competitive_watch": watch_unique, "sourcing_leads": leads, "market_pulse": pulse,
    }, glance=glance)
