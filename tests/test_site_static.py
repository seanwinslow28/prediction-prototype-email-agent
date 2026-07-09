from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_index_links_to_explainer_video_page():
    html = (ROOT / "site" / "index.html").read_text()
    assert "Email Agent Explainer Video" in html
    assert 'href="explainer.html"' in html
    assert "github.com" not in html
    assert "VIDEO_URL_PLACEHOLDER" not in html


def test_explainer_page_contains_video_and_companion_links():
    html = (ROOT / "site" / "explainer.html").read_text()
    assert "<title>Email Agent Explainer Video</title>" in html
    assert "assets/vcbrief-explainer.mp4" in html
    assert 'href="index.html">Back to briefing</a>' in html
    assert 'href="/"' not in html
    assert "https://prediction-trust-card.vercel.app" in html
    assert "https://prediction-eval-harness.vercel.app" in html
    assert "github.com" not in html
