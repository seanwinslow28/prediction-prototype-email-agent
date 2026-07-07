#!/usr/bin/env bash
# Regenerate the hosted static preview (public/index.html) from the agent's OWN render.
# The demo you host is literally what the agent produces — no hand-authored mockup.
# Usage: bash bin/build-preview.sh   (from an env where `python -m vcbrief.cli` runs)
set -euo pipefail
cd "$(dirname "$0")/.."

python -m vcbrief.cli --config config.example.toml >/dev/null

python - <<'PY'
import pathlib
banner = (
    '<div style="max-width:640px;margin:0 auto 16px;padding:10px 14px;background:#eef4ff;'
    'border:1px solid #cfe0ff;border-radius:8px;font-family:\'Public Sans\',system-ui,sans-serif;'
    'font-size:13px;color:#212b36">Static preview of the <strong>vcbrief</strong> VC Intelligence '
    'Briefing Agent&rsquo;s rendered email. Synthetic, illustrative data. '
    '<a href="https://github.com/seanwinslow28/crunchbase-prototype-email-agent" '
    'style="color:#146aff;text-decoration:none">Source &amp; docs &rarr;</a></div>'
)
html = pathlib.Path("out/digest_preview.html").read_text()
html = html.replace('<div class="wrap">', '<div class="wrap">\n ' + banner, 1)
pathlib.Path("public").mkdir(exist_ok=True)
pathlib.Path("public/index.html").write_text(html)
print("wrote public/index.html")
PY
