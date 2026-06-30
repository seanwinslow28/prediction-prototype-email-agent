# tests/test_narrate.py
import pytest
from vcbrief.narrate import narrate, has_no_fabricated_numbers, template_narrative

FACTS = {"96", "88", "400"}

def test_validator_passes_when_numbers_are_attributable():
    assert has_no_fabricated_numbers("NinjaOne hit 96 on a $400M round.", FACTS) is True

def test_validator_rejects_an_invented_number():
    assert has_no_fabricated_numbers("NinjaOne grew 250% last quarter.", FACTS) is False

def test_validator_handles_trailing_punctuation_on_prose_numbers():
    """Fact numbers followed by comma/period in prose must NOT be falsely flagged as fabricated.
    digest.computed_facts() strips trailing punctuation from JSON tokens; prose-side must match."""
    assert has_no_fabricated_numbers("Scores were 96, 88, and 400.", FACTS) is True

def test_narrate_falls_back_to_template_when_no_client(monkeypatch):
    from vcbrief.digest import Digest
    d = Digest(subject="s", is_baseline=False, sections={"momentum_movers": [], "new_events": [], "competitive_watch": [], "market_pulse": []})
    out = narrate(d, client=None)
    assert out == template_narrative(d)

def test_narrate_falls_back_when_llm_fabricates():
    from vcbrief.digest import Digest
    d = Digest(subject="s", is_baseline=False, sections={"momentum_movers": [{"name": "Acme", "score": 70, "confidence": "high", "why": ["x (+10 pts)"]}], "new_events": [], "competitive_watch": [], "market_pulse": []})
    class FabricatingClient:
        def complete(self, prompt: str) -> str: return "Acme is up 999% with $50B in revenue."
    out = narrate(d, client=FabricatingClient())
    assert out == template_narrative(d)     # fabrication rejected -> safe template
