# tests/test_signals.py
from vcbrief.data.mock_source import MockSource
from vcbrief.snapshot import Snapshot
from vcbrief.signals import detect_changes

def test_first_run_is_a_flagged_baseline():
    src = MockSource(); orgs = src.organizations(["ninjaone", "ramp"])
    result = detect_changes(prev=None, orgs=orgs)
    assert result.is_baseline is True
    assert result.signals == []          # baseline emits no change signals

def test_rerun_on_identical_data_surfaces_nothing():
    src = MockSource(); orgs = src.organizations(["ninjaone", "ramp"])
    first = detect_changes(prev=None, orgs=orgs)
    snap = Snapshot.from_detection(orgs, first)
    second = detect_changes(prev=snap, orgs=orgs)
    assert second.signals == []          # dedupe: nothing new
    assert second.is_baseline is False

def test_a_new_funding_round_is_detected_once():
    src = MockSource(); orgs = src.organizations(["ninjaone"])
    base = detect_changes(prev=None, orgs=orgs)
    snap = Snapshot.from_detection(orgs, base)
    # add a brand-new round
    from vcbrief.models import FundingRound
    import datetime as dt
    orgs[0].funding_rounds.append(FundingRound(
        uuid="r-new", investment_type="Series D", money_raised=200_000_000,
        announced_on=dt.date(2026, 6, 28), lead_investors=["A16Z"]))
    third = detect_changes(prev=snap, orgs=orgs)
    assert any(s.kind == "new_funding" for s in third.signals)
    snap2 = Snapshot.from_detection(orgs, third)
    fourth = detect_changes(prev=snap2, orgs=orgs)
    assert fourth.signals == []          # the same round never fires twice
