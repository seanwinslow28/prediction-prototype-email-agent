from vcbrief.digest import Digest
from vcbrief.render import render_html


def test_render_includes_score_and_decomposition():
    d = Digest(subject="3 moving", is_baseline=False, sections={
        "momentum_movers": [{"name": "NinjaOne", "company_id": "ninjaone", "score": 96,
                             "confidence": "high", "why": ["last round $400M (+24 pts)"]}],
        "new_events": [], "competitive_watch": [], "market_pulse": []})
    html = render_html(d, "NinjaOne is heating up.")
    assert "<html" in html.lower()
    assert "NinjaOne" in html and "96" in html
    assert "last round $400M" in html        # the 'why' is visible
