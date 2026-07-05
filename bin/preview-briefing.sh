#!/usr/bin/env bash
# Render the vcbrief briefing to an HTML preview and open it in the browser.
# No email, no SMTP credentials — a safe fallback for demos if wifi/SMTP is flaky.
set -euo pipefail

# repo root = parent of this script's dir
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

CONFIG="${VCBRIEF_CONFIG:-config.local.toml}"
PREVIEW_DIR="${VCBRIEF_PREVIEW_DIR:-out}"
PREVIEW="$PREVIEW_DIR/digest_preview.html"

# Prefer the local config; fall back to the committed demo config (preview needs no real inbox).
if [[ ! -f "$CONFIG" ]]; then
  if [[ -f config.example.toml ]]; then
    CONFIG=config.example.toml
  else
    echo "ERROR: no config found (looked for $CONFIG and config.example.toml)." >&2
    exit 1
  fi
fi

if [[ ! -d .venv ]]; then
  echo "ERROR: .venv not found. Run: python -m venv .venv && . .venv/bin/activate && pip install -e '.[dev]'" >&2
  exit 1
fi
# shellcheck disable=SC1091
. .venv/bin/activate

# Optional first arg: --fresh removes the snapshot so this run is a clean baseline.
if [[ "${1:-}" == "--fresh" ]]; then
  rm -f "${VCBRIEF_SNAPSHOT:-$PREVIEW_DIR/snapshot.json}"
  echo "(fresh baseline: removed prior snapshot)"
fi

python -m vcbrief.cli --config "$CONFIG" --preview-dir "$PREVIEW_DIR"

# Open in the default browser (macOS `open`; Linux `xdg-open`; else print the path).
if command -v open >/dev/null 2>&1; then
  open "$PREVIEW"
elif command -v xdg-open >/dev/null 2>&1; then
  xdg-open "$PREVIEW"
else
  echo "Preview at: $PREVIEW (open it in a browser)"
fi
