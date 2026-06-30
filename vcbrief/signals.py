# vcbrief/signals.py
from __future__ import annotations
from typing import Literal
from pydantic import BaseModel
from vcbrief.models import Organization
from vcbrief.snapshot import Snapshot

# "momentum_shift" is a forward-declared kind for a later layer; detect_changes does
# not emit it yet (it would need its own id scheme + seen-set for dedupe).
SignalKind = Literal["new_funding", "news", "momentum_shift"]


class Signal(BaseModel):
    id: str                     # stable identity -> exact dedupe
    kind: SignalKind
    company_id: str
    summary: str


class Detection(BaseModel):
    signals: list[Signal]
    is_baseline: bool


def detect_changes(prev: Snapshot | None, orgs: list[Organization]) -> Detection:
    seen_rounds = set(prev.funding_round_ids) if prev else set()
    seen_news = set(prev.news_ids) if prev else set()
    delivered = set(prev.delivered_signal_ids) if prev else set()
    is_baseline = prev is None
    signals: list[Signal] = []
    for org in orgs:
        for r in org.funding_rounds:
            sid = f"funding:{r.uuid}"
            if not is_baseline and r.uuid not in seen_rounds and sid not in delivered:
                signals.append(Signal(id=sid, kind="new_funding", company_id=org.permalink,
                    summary=f"{org.name} raised a {r.investment_type} (${r.money_raised/1e6:.0f}M) on {r.announced_on.isoformat()}"))
        for n in org.news:
            sid = f"news:{n.uuid}"
            if not is_baseline and n.uuid not in seen_news and sid not in delivered:
                signals.append(Signal(id=sid, kind="news", company_id=org.permalink, summary=n.title))
    return Detection(signals=signals, is_baseline=is_baseline)
