from vcbrief.data.mock_source import MockSource
from vcbrief.momentum import score_company, FACTOR_WEIGHTS

def test_score_is_decomposable_and_sums_to_total():
    src = MockSource(); uni = src.all_organizations()
    ninja = src.organizations(["ninjaone"])[0]
    ms = score_company(ninja, uni)
    assert 0 <= ms.score <= 100
    assert ms.factors, "must expose contributing factors"
    total = round(sum(f.contribution for f in ms.factors))
    assert abs(total - ms.score) <= 1            # score == sum of contributions
    assert all(f.evidence for f in ms.factors)   # every factor has a 'why'

def test_score_is_reproducible():
    src = MockSource(); uni = src.all_organizations()
    ninja = src.organizations(["ninjaone"])[0]
    assert score_company(ninja, uni).score == score_company(ninja, uni).score

def test_weights_are_equal_by_default():
    assert len(set(FACTOR_WEIGHTS.values())) == 1   # Dawes: equal weights v0

def test_missing_input_lowers_confidence_not_imputed():
    src = MockSource(); uni = src.all_organizations()
    ninja = src.organizations(["ninjaone"])[0]
    ninja.headcount_delta_pct = float("nan")        # simulate a missing input
    ms = score_company(ninja, uni)
    assert "headcount_growth" in ms.missing_inputs
    assert ms.confidence in ("low", "medium")

def test_two_missing_inputs_yield_low_confidence():
    src = MockSource(); uni = src.all_organizations()
    ninja = src.organizations(["ninjaone"])[0]
    ninja.headcount_delta_pct = float("nan")        # missing #1
    ninja.funding_rounds = []                        # missing #2 (last_round_size -> nan)
    ms = score_company(ninja, uni)
    assert set(ms.missing_inputs) >= {"headcount_growth", "last_round_size"}
    assert ms.confidence == "low"                    # >=2 missing -> low, never imputed
