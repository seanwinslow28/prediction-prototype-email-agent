from vcbrief.digest import Digest
from vcbrief.narrate import Lede
from vcbrief.render import render_html


def test_render_includes_score_and_decomposition():
    d = Digest(subject="3 moving", is_baseline=False, sections={
        "momentum_movers": [{"name": "NinjaOne", "company_id": "ninjaone", "score": 96,
                             "confidence": "high", "why": ["last round $400M (+24 pts)"]}],
        "new_events": [], "competitive_watch": [], "market_pulse": []})
    html = render_html(d, Lede(compounding="NinjaOne is heating up."))
    assert "<html" in html.lower()
    assert "NinjaOne" in html and "96" in html
    assert "last round $400M" in html        # the 'why' is visible


def test_render_shows_action_calibration_sourcing_and_market_pulse():
    d = Digest(subject="x", is_baseline=False, sections={
        "momentum_movers": [{
            "name": "NinjaOne", "company_id": "ninjaone", "score": 88, "confidence": "high",
            "why": ["headcount contracting"], "action": "intervene", "action_label": "Intervene",
            "rationale": "High surface heat but contracting headcount.",
            "trust": "verify", "trust_label": "Verify", "trust_why": "Corroborate before acting.",
        }],
        "new_events": [], "competitive_watch": [],
        "sourcing_leads": [{
            "name": "OpenAI", "company_id": "openai", "categories": ["Artificial Intelligence"],
            "score": 97, "action_label": "Source", "rationale": "Gaining momentum next to your portfolio.",
            "trust": "reliable", "trust_label": "Reliable", "trust_why": "Recent dated round.",
        }],
        "market_pulse": [{"market": "FinTech", "portfolio_count": 2}]})
    html = render_html(d, Lede(compounding="narrative"))
    assert "Intervene" in html and "Verify" in html          # action + calibration chips
    assert "Sourcing leads" in html and "OpenAI" in html     # the source lead renders
    assert "Market pulse" in html and "FinTech" in html      # the previously-hidden section
