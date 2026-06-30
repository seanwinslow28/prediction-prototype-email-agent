# vcbrief — VC Intelligence Briefing Agent

An agent that watches a venture fund's **portfolio, competitors, and markets** in
Crunchbase-shaped data and emails the partner + their team a periodic briefing led by an
**explainable momentum score** — "this company is heating up, and here's the evidence" —
never a raw data dump. Synthetic, illustrative data only.

Built **spec-first** to prove a point: you plan an agent like this, you don't vibe-code it,
so it doesn't break. The full story is in [`docs/`](./docs).

## Status: skeleton

The foundational layer is **real and runnable** — typed Crunchbase-shaped models, a read-only
`DataSource` seam, and a 12-company seeded fixture (Cedarbridge Ventures). The logic modules
are **typed stubs** that raise `NotImplementedError` pointing at their task in
[`docs/03-implementation-plan.md`](./docs/03-implementation-plan.md). Build them test-first
from that plan.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest -q                       # the skeleton smoke test is green
```

Once the plan is executed:

```bash
python -m vcbrief.cli --config config.example.toml          # writes out/digest_preview.html
# on-demand real send (needs SMTP env + a non-empty recipient list):
export VCBRIEF_SMTP_HOST=smtp.gmail.com VCBRIEF_SMTP_PORT=587 \
       VCBRIEF_SMTP_USER=you@gmail.com VCBRIEF_SMTP_PASS=app-password \
       VCBRIEF_SMTP_FROM=you@gmail.com
python -m vcbrief.cli --config config.example.toml --send
```

## How it works (and how it doesn't break)

- **Data seam** — everything reads through `DataSource` (`data/base.py`). `MockSource` serves
  the fixture today; `CrunchbaseSource` (a documented stub) is the one-class swap to the real
  v4 API, with the rate-limit / pagination / auth concerns written down.
- **Momentum is a transparent rubric** (`momentum.py`) — a weighted sum of percentile-normalized
  leading indicators (Dawes 1979: equal weights on standardized inputs). **The rubric owns every
  number; the LLM only narrates the why** from the computed factors. A fabrication validator
  rejects any number the prose invents.
- **No noise** — snapshot-diff dedupe means a signal never appears in two briefings.
- **Guarded send** — the digest renders to an HTML preview by default; a real email requires
  `--send` **and** SMTP creds **and** a non-empty recipient list, or it refuses cleanly.
- **The intent spec cleared an audit gate** ([`docs/02b-intent-audit.md`](./docs/02b-intent-audit.md),
  25/25) before any of this was planned.

## Docs

| File | What |
|---|---|
| `docs/00-research-brief.md` | Cited research: the market gap, predictive signals, the Crunchbase schema, the language call |
| `docs/01-prd.md` (+ `01b-prd-red-team.md`) | Product requirements + the red-team that hardened them |
| `docs/02-intent-spec.md` (+ `02b-intent-audit.md`) | The 25/25 audited intent spec — the contract |
| `docs/03-implementation-plan.md` | The test-first build plan (execute this in Claude Code) |
