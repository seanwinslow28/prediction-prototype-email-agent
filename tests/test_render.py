from vcbrief.digest import Digest, GlanceCounts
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


def test_render_has_document_metadata_and_main_landmark():
    d = _empty_digest(subject="Cedarbridge briefing")
    html = render_html(d, Lede(compounding="No notable movement."))
    assert '<html lang="en">' in html
    assert '<meta name="viewport" content="width=device-width, initial-scale=1">' in html
    assert "<title>Cedarbridge briefing</title>" in html
    assert '<main class="wrap">' in html and "</main>" in html
    assert 'style="color:#9aa7b2' not in html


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


def _empty_digest(**overrides):
    d = {"subject": "x", "is_baseline": False,
         "sections": {"momentum_movers": [], "new_events": [], "competitive_watch": [],
                       "sourcing_leads": [], "market_pulse": []}}
    d.update(overrides)
    return Digest(**d)


def test_render_has_glance_chips():
    d = _empty_digest(glance=GlanceCounts(movers_count=4, attention_count=1, sourcing_count=2))
    html = render_html(d, Lede(compounding="Portfolio is compounding."))
    assert "4 momentum movers" in html
    assert "1 needs a look" in html
    assert "2 sourcing leads" in html
    assert 'class="lede"' in html
    assert "white-space:pre-line" not in html


def test_render_glance_chips_pluralize_singular():
    d = _empty_digest(glance=GlanceCounts(movers_count=1, attention_count=2, sourcing_count=1))
    html = render_html(d, Lede(compounding="Portfolio is compounding."))
    assert "1 momentum mover" in html
    assert "momentum movers" not in html
    assert "2 need a look" in html
    assert "1 sourcing lead" in html
    assert "sourcing leads" not in html


def test_render_hides_zero_chips():
    d = _empty_digest(glance=GlanceCounts(movers_count=3, attention_count=0, sourcing_count=0))
    html = render_html(d, Lede(compounding="Portfolio is compounding."))
    assert "needs a look" not in html
    assert "need a look" not in html
    assert "sourcing lead" not in html
    assert "3 momentum movers" in html


def test_render_bolds_exception_sentence():
    d = _empty_digest(glance=GlanceCounts(movers_count=0))
    html = render_html(d, Lede(compounding="A is fine.", exception="X needs a look.", off_portfolio=""))
    assert "<strong>X needs a look.</strong>" in html

    html_no_exception = render_html(d, Lede(compounding="A is fine.", exception="", off_portfolio=""))
    lede_start = html_no_exception.index('class="lede"')
    lede_para = html_no_exception[lede_start:html_no_exception.index("</p>", lede_start)]
    assert "<strong>" not in lede_para


def test_render_lede_stays_escaped():
    d = _empty_digest(glance=GlanceCounts(movers_count=0))
    html = render_html(d, Lede(compounding="ok.", exception="<script>alert(1)</script>", off_portfolio=""))
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;" in html


def test_render_overflow_line_present_when_truncated():
    """Movers/sourcing overflow are recomputed every run — nothing is 'held'; only
    new_events (snapshot-tracked, dedupe-guarded) genuinely carries over to next briefing."""
    d = _empty_digest(glance=GlanceCounts(movers_count=1), overflow={"momentum_movers": 3},
                       sections={"momentum_movers": [{"name": "A", "company_id": "a", "score": 50,
                                                       "confidence": "high", "why": []}],
                                 "new_events": [], "competitive_watch": [],
                                 "sourcing_leads": [], "market_pulse": []})
    html = render_html(d, Lede(compounding="A is compounding."))
    assert "+3 more above threshold." in html
    assert "held for next briefing" not in html


def test_render_events_overflow_line_says_held_for_next_briefing():
    d = _empty_digest(glance=GlanceCounts(movers_count=0), overflow={"new_events": 2},
                       sections={"momentum_movers": [], "new_events": [
                           {"company_id": "a", "kind": "round", "summary": "A raised."}],
                                 "competitive_watch": [], "sourcing_leads": [], "market_pulse": []})
    html = render_html(d, Lede(compounding="Nothing moving."))
    assert "+2 more new events, held for next briefing." in html
    assert "above threshold" not in html


def test_render_no_overflow_line_when_nothing_truncated():
    d = _empty_digest(glance=GlanceCounts(movers_count=0), overflow={})
    html = render_html(d, Lede(compounding="Nothing moving."))
    assert "more above threshold" not in html
    assert "held for next briefing" not in html
