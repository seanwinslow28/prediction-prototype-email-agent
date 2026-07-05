#!/usr/bin/env bash
# Send the vcbrief VC briefing email. Wraps the CLI so a slash command (or you)
# can trigger a live send without re-typing exports.
#
# Credentials: uses VCBRIEF_SMTP_* already in the environment if present; otherwise
# sources them from a gitignored .env at the repo root. The .env holds your Gmail
# app password — never commit it.
set -euo pipefail

# repo root = parent of this script's dir
cd "$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

CONFIG="${VCBRIEF_CONFIG:-config.local.toml}"

if [[ ! -f "$CONFIG" ]]; then
  echo "ERROR: config '$CONFIG' not found. Create config.local.toml with your real recipient(s)," >&2
  echo "       or set VCBRIEF_CONFIG to a valid config path." >&2
  exit 1
fi

# Load SMTP creds from .env only for any var not already set in the environment.
if [[ -z "${VCBRIEF_SMTP_PASS:-}" && -f .env ]]; then
  set -a; # shellcheck disable=SC1091
  . ./.env
  set +a
fi

if [[ -z "${VCBRIEF_SMTP_PASS:-}" ]]; then
  echo "ERROR: SMTP credentials not found. Paste your Gmail app password into .env" >&2
  echo "       (copy .env.example to .env and fill VCBRIEF_SMTP_PASS)." >&2
  exit 1
fi

if [[ ! -d .venv ]]; then
  echo "ERROR: .venv not found. Run: python -m venv .venv && . .venv/bin/activate && pip install -e '.[dev]'" >&2
  exit 1
fi
# shellcheck disable=SC1091
. .venv/bin/activate

# Optional first arg: --fresh removes the snapshot so this run is a clean baseline.
if [[ "${1:-}" == "--fresh" ]]; then
  rm -f "${VCBRIEF_SNAPSHOT:-out/snapshot.json}"
  echo "(fresh baseline: removed prior snapshot)"
fi

exec python -m vcbrief.cli --config "$CONFIG" --send
