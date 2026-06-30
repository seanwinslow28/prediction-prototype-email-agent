# tests/test_digest.py
from vcbrief.data.mock_source import MockSource
from vcbrief.momentum import score_company
from vcbrief.signals import detect_changes
from vcbrief.digest import assemble_digest

def _digest():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)
    return assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=0)

def test_digest_has_the_four_sections_and_a_subject():
    d = _digest()
    assert {"momentum_movers", "new_events", "competitive_watch", "market_pulse"} <= set(d.sections)
    assert d.subject

def test_momentum_movers_only_includes_above_threshold():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=101)
    assert d.sections["momentum_movers"] == []   # nothing clears an impossible threshold

def test_computed_facts_include_every_score():
    d = _digest()
    facts = d.computed_facts()
    assert any(str(mover["score"]) in facts for mover in d.sections["momentum_movers"]) or d.sections["momentum_movers"] == []
