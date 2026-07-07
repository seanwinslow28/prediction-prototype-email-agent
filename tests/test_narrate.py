# tests/test_narrate.py
import json
import re
import pytest
from vcbrief.narrate import narrate, has_no_fabricated_numbers, template_narrative, Lede
from vcbrief.digest import Digest

FACTS = {"96", "88", "400"}

def test_validator_passes_when_numbers_are_attributable():
    assert has_no_fabricated_numbers("NinjaOne hit 96 on a $400M round.", FACTS) is True

def test_validator_rejects_an_invented_number():
    assert has_no_fabricated_numbers("NinjaOne grew 250% last quarter.", FACTS) is False

def test_validator_handles_trailing_punctuation_on_prose_numbers():
    """Fact numbers followed by comma/period in prose must NOT be falsely flagged as fabricated.
    digest.computed_facts() strips trailing punctuation from JSON tokens; prose-side must match."""
    assert has_no_fabricated_numbers("Scores were 96, 88, and 400.", FACTS) is True

def test_narrate_falls_back_to_template_when_no_client():
    d = Digest(subject="s", is_baseline=False, sections={"momentum_movers": [], "new_events": [], "competitive_watch": [], "market_pulse": []})
    out = narrate(d, client=None)
    assert out == template_narrative(d)

def test_narrate_falls_back_when_llm_fabricates():
    # action/trust are non-attention values (matches the prior m.get(...) None defaults'
    # grouping) — is_attention() now requires these keys, per the real Digest contract
    # every assemble_digest()-built mover always carries.
    d = Digest(subject="s", is_baseline=False, sections={"momentum_movers": [{"name": "Acme", "score": 70, "confidence": "high", "why": ["x (+10 pts)"], "action": "double_down", "trust": "reliable"}], "new_events": [], "competitive_watch": [], "market_pulse": []})
    class FabricatingClient:
        def complete(self, prompt: str) -> str:
            return json.dumps({"compounding": "Acme is up 999% with $50B in revenue.", "exception": "", "off_portfolio": ""})
    out = narrate(d, client=FabricatingClient())
    assert out == template_narrative(d)     # fabrication rejected -> safe template


def _five_company_digest():
    from vcbrief.data.mock_source import MockSource
    from vcbrief.momentum import score_company
    from vcbrief.signals import detect_changes
    from vcbrief.digest import assemble_digest
    src = MockSource(); uni = src.all_organizations()
    orgs = src.organizations(["ninjaone", "ramp", "wiz", "anthropic", "deel"])
    scores = {o.permalink: score_company(o, uni) for o in orgs}
    det = detect_changes(prev=None, orgs=orgs)
    d = assemble_digest(orgs=orgs, scores=scores, detection=det, universe=uni, threshold=50, max_sourcing=2)
    # detect_changes(prev=None) always marks baseline; force non-baseline so the lede
    # exercises the synthesis path (glance/movers computation is unaffected by is_baseline).
    return d.model_copy(update={"is_baseline": False})


def test_template_narrative_is_synthesis():
    d = _five_company_digest()
    lede = template_narrative(d)
    assert re.search(r"\d", lede.text()) is None                       # numbers-free
    non_empty = [p for p in (lede.compounding, lede.exception, lede.off_portfolio) if p]
    assert len(non_empty) <= 3                                         # at most 3 sentences
    assert "NinjaOne" in lede.exception                                # names the attention company
    for name in ("Anthropic", "Wiz", "Ramp"):
        assert name in lede.compounding


def test_template_narrative_baseline_copy_unchanged():
    d = Digest(subject="s", is_baseline=True, sections={"momentum_movers": [], "new_events": [], "competitive_watch": [], "market_pulse": []})
    lede = template_narrative(d)
    assert lede.compounding == ("Baseline briefing — first run. Tracking begins from here; "
                                 "future briefings show only what changed.")
    assert lede.exception == ""
    assert lede.off_portfolio == ""


def test_narrate_llm_happy_path_returns_llm_parts():
    d = Digest(subject="s", is_baseline=False, sections={"momentum_movers": [], "new_events": [], "competitive_watch": [], "market_pulse": []})
    class FakeClient:
        def complete(self, prompt: str) -> str:
            return json.dumps({"compounding": "Acme is compounding on strength.",
                                "exception": "", "off_portfolio": ""})
    lede = narrate(d, client=FakeClient())
    assert lede == Lede(compounding="Acme is compounding on strength.", exception="", off_portfolio="")


def test_narrate_llm_numeral_falls_back_to_template():
    d = Digest(subject="s", is_baseline=False, sections={"momentum_movers": [], "new_events": [], "competitive_watch": [], "market_pulse": []})
    class FakeClient:
        def complete(self, prompt: str) -> str:
            return json.dumps({"compounding": "Acme is up 12% today.", "exception": "", "off_portfolio": ""})
    lede = narrate(d, client=FakeClient())
    assert lede == template_narrative(d)


def test_narrate_llm_numeral_falls_back_to_template_on_baseline():
    """The digit gate must apply on the baseline path too — there is no reason an
    LLM-authored baseline lede may contain numerals. The digit here ("12") is deliberately
    a real computed fact (score + why-pts) so the fabrication validator alone would pass it,
    isolating the digit-gate's own baseline behavior."""
    d = Digest(subject="s", is_baseline=True, sections={
        "momentum_movers": [{"name": "Acme", "score": 12, "confidence": "high", "why": ["x (+12 pts)"]}],
        "new_events": [], "competitive_watch": [], "market_pulse": []})

    class FakeClient:
        def complete(self, prompt: str) -> str:
            return json.dumps({"compounding": "Acme scored 12 this cycle.", "exception": "", "off_portfolio": ""})
    lede = narrate(d, client=FakeClient())
    assert lede == template_narrative(d)


def test_narrate_blank_llm_lede_falls_back_to_template():
    """An empty-but-valid LLM reply ({}) passes key/type validation, the fabrication
    validator, and the digit gate vacuously — it must still not silently return a blank lede."""
    d = _five_company_digest()

    class BlankClient:
        def complete(self, prompt: str) -> str:
            return "{}"
    lede = narrate(d, client=BlankClient())
    assert lede == template_narrative(d)


def test_narrate_non_json_reply_falls_back():
    d = Digest(subject="s", is_baseline=False, sections={"momentum_movers": [], "new_events": [], "competitive_watch": [], "market_pulse": []})
    class FakeClient:
        def complete(self, prompt: str) -> str:
            return "not json at all"
    lede = narrate(d, client=FakeClient())
    assert lede == template_narrative(d)
