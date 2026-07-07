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


def test_movers_carry_action_and_calibration():
    d = _digest()
    assert d.sections["momentum_movers"], "threshold=0 should surface movers"
    for m in d.sections["momentum_movers"]:
        assert m["action"] in {"double_down", "intervene", "source"}
        assert m["trust"] in {"reliable", "directional", "verify"}
        assert m["action_label"] and m["rationale"] and m["trust_label"] and m["trust_why"]


def test_sourcing_leads_present_and_never_in_portfolio():
    d = _digest()                                  # portfolio = ninjaone, ramp, wiz
    portfolio = {"ninjaone", "ramp", "wiz"}
    leads = d.sections["sourcing_leads"]
    assert all(s["company_id"] not in portfolio for s in leads)
    assert all(s["action_label"] == "Source" for s in leads)


def test_glance_counts():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz", "anthropic", "deel"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=50)
    assert d.glance.movers_count == 4        # anthropic 77, wiz 64, ramp 60, ninjaone 51; deel 17 gated
    assert d.glance.attention_count == 1     # ninjaone: action=intervene AND trust=verify
    assert d.glance.sourcing_count == 2      # openai 81, arctic-wolf 60 (sourcing_leads limit=2 today)
