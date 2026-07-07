"""Crunchbase-native HTML render. BUILD per docs/03-implementation-plan.md Task 9."""
from __future__ import annotations
from pathlib import Path
from jinja2 import Environment, FileSystemLoader
from vcbrief.digest import Digest
from vcbrief.narrate import Lede

# autoescape=True (NOT select_autoescape) — the template is named digest.html.j2, whose last
# extension is ".j2", which select_autoescape(["html"]) would NOT match, silently disabling
# escaping and allowing HTML injection from company/news fields. See docs/07-security-audit.md #1.
_ENV = Environment(
    loader=FileSystemLoader(str(Path(__file__).parent.parent / "templates")),
    autoescape=True,
)


def render_html(digest: Digest, lede: Lede) -> str:
    # narrative=lede.text() keeps today's {{ narrative }} template working; lede=lede lets
    # a later template task switch to the 3-part structure (bolding the exception sentence).
    return _ENV.get_template("digest.html.j2").render(d=digest, narrative=lede.text(), lede=lede)
