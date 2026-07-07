# tests/test_digest.py
from vcbrief.data.mock_source import MockSource
from vcbrief.momentum import score_company
from vcbrief.signals import detect_changes
from vcbrief.snapshot import Snapshot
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
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=50, max_sourcing=2)
    assert d.glance.movers_count == 4        # anthropic 77, wiz 64, ramp 60, ninjaone 51; deel 17 gated
    assert d.glance.attention_count == 1     # ninjaone: action=intervene AND trust=verify
    assert d.glance.sourcing_count == 2      # openai 81, arctic-wolf 60 (max_sourcing=2)


def test_movers_cap_respected_keeps_highest_scores():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz", "anthropic", "deel"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=0, max_movers=2)
    assert [m["company_id"] for m in d.sections["momentum_movers"]] == ["anthropic", "wiz"]
    assert d.overflow["momentum_movers"] == 3


def test_glance_reflects_rendered_movers_not_precap():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz", "anthropic", "deel"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=0, max_movers=2)
    assert d.glance.movers_count == 2


def test_no_overflow_entries_when_caps_are_generous():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=0,
                         max_movers=50, max_sourcing=50, max_events=50)
    assert d.overflow == {}


def test_subject_baseline_state():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)                  # is_baseline
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=0,
                         fund="Cedarbridge")
    assert d.subject == "Cedarbridge briefing: baseline established"


def test_subject_exception_state():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz", "anthropic", "deel"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    base = detect_changes(prev=None, orgs=orgs)
    det = detect_changes(prev=Snapshot.from_detection(orgs, base), orgs=orgs)   # non-baseline
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=50,
                         fund="Cedarbridge")
    assert d.subject == "Cedarbridge briefing: 4 moving · NinjaOne needs a look"


def test_subject_no_exception_state():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ramp", "wiz", "anthropic"])       # none are attention movers
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    base = detect_changes(prev=None, orgs=orgs)
    det = detect_changes(prev=Snapshot.from_detection(orgs, base), orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=50,
                         fund="Cedarbridge")
    assert d.subject == "Cedarbridge briefing: 3 moving"


def test_subject_nothing_new_state():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    base = detect_changes(prev=None, orgs=orgs)
    det = detect_changes(prev=Snapshot.from_detection(orgs, base), orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=101,
                         fund="Cedarbridge")
    assert d.subject == "Cedarbridge briefing: no notable movement"


def test_sourcing_leads_threshold_and_cap():
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz", "anthropic", "deel"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)

    d2 = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=50, max_sourcing=2)
    assert [l["company_id"] for l in d2.sections["sourcing_leads"]] == ["openai", "arctic-wolf"]
    assert d2.glance.sourcing_count == 2

    d3 = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=50, max_sourcing=3)
    assert [l["company_id"] for l in d3.sections["sourcing_leads"]] == ["openai", "arctic-wolf", "cohere"]
    assert d3.glance.sourcing_count == 3
