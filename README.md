# vcbrief — VC Intelligence Briefing Agent

An agent that watches a venture fund's **portfolio, competitors, and markets** in
Crunchbase-shaped data and emails the partner + their team a periodic briefing led by an
**explainable momentum score** — "this company is heating up, and here's the evidence" —
never a raw data dump. Synthetic, illustrative data only.

Built **spec-first** to prove a point: you plan an agent like this, you don't vibe-code it,
so it doesn't break. The full story is in [`docs/`](./docs).

## For the Crunchbase team

Everything below runs offline on synthetic data — no API key, no network, no setup traps:

```bash
git clone https://github.com/seanwinslow28/prediction-prototype-email-agent.git
cd prediction-prototype-email-agent
python -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"
pytest -q                                             # 86 tests, fully offline
python -m vcbrief.cli --config config.example.toml    # writes out/digest_preview.html
```

Open `out/digest_preview.html`, then run the CLI once more: the first run is the flagged
baseline by design, and the second run is the synthesized briefing the agent actually emails.
The PM reasoning and edge-case decisions are in [`EXPLAIN.md`](./EXPLAIN.md); the spec-first
trail (research brief → PRD → red-team → 25/25 audited intent spec → test-first plan) is in
[`docs/`](./docs).

## Status: V1 complete, plus a follow-up upgrade

The full P0 vertical slice is built and green: typed Crunchbase-shaped models, a read-only
`DataSource` seam over a 12-company seeded fixture (Cedarbridge Ventures), the transparent
momentum rubric, snapshot-diff signal dedupe, digest assembly, LLM narration behind a fabrication
validator, HTML render, and a three-gate guarded send, wired end-to-end behind a CLI. Built
test-first from [`docs/03-implementation-plan.md`](./docs/03-implementation-plan.md); the suite
runs fully offline (no network, no API key).

On top of P0 sits the **Action + Calibration** layer ([`docs/08-followup-action-calibration.md`](./docs/08-followup-action-calibration.md)):
every flagged company now carries a recommended action (double down / intervene / source) and a
calibration read (reliable / directional / verify) of how much to trust it. That calibration read is
the seam to the two sibling prototypes in this "trust engine" family, the
[Prediction Trust Card](https://prediction-trust-card.vercel.app) and the
[Eval Harness](https://prediction-eval-harness.vercel.app): here it is evidence quality
on synthetic data; in production it is the Harness's per-segment hit-rate.

**Requires Python 3.11+**
```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest -q                       # full suite green (86 tests, offline)
```

Generate a briefing preview from the demo config:

```bash
python -m vcbrief.cli --config config.example.toml          # writes out/digest_preview.html
```

Open `out/digest_preview.html` — momentum movers show a score and the decomposed "why"; the
first run is a flagged baseline, and re-running surfaces only what changed. On-demand real send
(refuses cleanly unless `--send` **and** SMTP env **and** a non-empty recipient list are all present):

```bash
export VCBRIEF_SMTP_HOST=smtp.gmail.com VCBRIEF_SMTP_PORT=587 \
       VCBRIEF_SMTP_USER=you@gmail.com VCBRIEF_SMTP_PASS=app-password \
       VCBRIEF_SMTP_FROM=you@gmail.com
python -m vcbrief.cli --config config.example.toml --send
```

For a repeatable one-command demo send, copy `.env.example` → `.env` (gitignored) and paste a
Gmail App Password into `VCBRIEF_SMTP_PASS`, put a real inbox in `config.local.toml` (gitignored),
then run `bash bin/send-briefing.sh`. In Claude Code that's wrapped as two slash commands: `/send-briefing`
([.claude/commands/send-briefing.md](.claude/commands/send-briefing.md)) for the live email, and
`/preview-briefing` ([.claude/commands/preview-briefing.md](.claude/commands/preview-briefing.md))
to render the HTML and open it in the browser with no email/SMTP — a safe fallback if the network
is flaky. Credentials stay out of the repo; the CLI exits cleanly (no traceback) on a refused gate,
bad password, or SMTP error. Append `--fresh` to either to send/show the first-run baseline.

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
- **Action + Calibration** — each flag carries a recommended move (double down / intervene / source)
  and a "how much to trust this" read, computed in `prescribe.py`, never by the LLM. See [`docs/08`](./docs/08-followup-action-calibration.md).
- **The intent spec cleared an audit gate** ([`docs/02b-intent-audit.md`](./docs/02b-intent-audit.md),
  25/25) before any of this was planned.

## Docs

| File | What |
|---|---|
| `docs/00-research-brief.md` | Cited research: the market gap, predictive signals, the Crunchbase schema, the language call |
| `docs/01-prd.md` (+ `01b-prd-red-team.md`) | Product requirements + the red-team that hardened them |
| `docs/02-intent-spec.md` (+ `02b-intent-audit.md`) | The 25/25 audited intent spec — the contract |
| `docs/03-implementation-plan.md` | The test-first build plan (execute this in Claude Code) |
| `docs/08-followup-action-calibration.md` | The follow-up upgrade: what I added, why, and the prioritized V2 |
