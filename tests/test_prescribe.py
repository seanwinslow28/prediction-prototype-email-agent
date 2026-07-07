# tests/test_prescribe.py — golden cases for the Action + Calibration layer (docs/08).
from vcbrief.data.mock_source import MockSource
from vcbrief.momentum import score_company
from vcbrief.prescribe import prescribe, sourcing_leads


def _load(permalink):
    src = MockSource()
    uni = src.all_organizations()
    org = src.organizations([permalink])[0]
    return org, score_company(org, uni), uni


def test_healthy_portfolio_riser_is_double_down_reliable():
    org, score, _ = _load("ramp")            # +22% headcount, recent Series E, inputs complete
    p = prescribe(org, score, is_portfolio=True)
    assert p.action == "double_down"
    assert p.trust == "reliable"
    assert p.action_label and p.rationale and p.trust_label and p.trust_why


def test_contracting_portfolio_company_is_intervene_and_verify():
    org, score, _ = _load("ninjaone")        # high surface heat but headcount -3%
    p = prescribe(org, score, is_portfolio=True)
    assert p.action == "intervene"
    assert p.trust == "verify"               # calibrate, don't suppress — inside the agent


def test_non_portfolio_company_is_a_source_lead():
    org, score, _ = _load("openai")
    p = prescribe(org, score, is_portfolio=False)
    assert p.action == "source"


def test_missing_input_forces_verify():
    src = MockSource(); uni = src.all_organizations()
    org = src.organizations(["ramp"])[0]
    org.headcount_delta_pct = float("nan")   # simulate a missing momentum input
    score = score_company(org, uni)
    p = prescribe(org, score, is_portfolio=True)
    assert p.trust == "verify"               # thin evidence is a lead, not a call


def test_prescription_is_deterministic():
    org, score, _ = _load("wiz")
    assert prescribe(org, score, is_portfolio=True) == prescribe(org, score, is_portfolio=True)


def test_sourcing_leads_are_non_portfolio_ranked_and_capped():
    src = MockSource(); uni = src.all_organizations()
    portfolio = src.organizations(["ramp"])          # a FinTech portfolio of one
    leads = sourcing_leads(portfolio, uni, limit=2)
    assert len(leads) <= 2
    perms = {o.permalink for o, _ in leads}
    assert "ramp" not in perms                        # never surface yourself
    scores = [s.score for _, s in leads]
    assert scores == sorted(scores, reverse=True)     # ranked by momentum
