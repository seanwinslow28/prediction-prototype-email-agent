"""Crunchbase-native HTML render. BUILD per docs/03-implementation-plan.md Task 9."""
from __future__ import annotations
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from vcbrief.digest import Digest

# autoescape=True (NOT select_autoescape) — the template is named digest.html.j2, whose last
# extension is ".j2", which select_autoescape(["html"]) would NOT match, silently disabling
# escaping and allowing HTML injection from company/news fields. See docs/07-security-audit.md #1.
_ENV = Environment(
    loader=FileSystemLoader(str(Path(__file__).parent.parent / "templates")),
    autoescape=True,
)


def render_html(digest: Digest, narrative: str) -> str:
    return _ENV.get_template("digest.html.j2").render(d=digest, narrative=narrative)
