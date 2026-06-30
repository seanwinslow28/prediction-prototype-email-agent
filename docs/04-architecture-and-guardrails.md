# How it works, and how I kept it from breaking

A walkthrough for the product team. The thesis behind this prototype is a process claim: *you spec and plan an agent like this — you don't vibe-code it — so it doesn't break.* This doc shows the architecture and, more importantly, the seven places breakage was designed out.

## What it is, in one line

An agent that watches a fund's portfolio, competitors, and markets in Crunchbase-shaped data and emails the partner + team a periodic briefing led by an **explainable momentum score** — the score plus the evidence that produced it — not a raw data dump.

## The shape: one deterministic core, two consumers

```
config.toml ──┐
              ▼
   ┌───────────────────────────────────────────────┐
   │  CORE  (shared, deterministic, NO LLM)         │
   │  data/     DataSource seam                      │
   │            └ MockSource (today)                 │
   │            └ CrunchbaseSource (one-class swap)  │ ← the seam
   │  derive/   competitors_for / markets_for        │
   │  momentum/ the transparent rubric  ← the hero   │
   │  signals/  detect_changes + snapshot dedupe     │
   └───────────────┬───────────────────────────────┘
                   ▼
        digest → narrate (LLM writes the WHY) → render (HTML) → email_send (guarded)
```

The core never calls an LLM and computes every number. The LLM enters at exactly one point — turning the already-computed facts into readable prose — and a validator polices even that.

## The hero: an explainable momentum score

A `MomentumScore` is a 0–100 number per company built as a **weighted sum of percentile-normalized leading indicators** (funding recency, last-round size, headcount growth, competitor density). The design choices are deliberate and research-backed:

- **Equal weights on standardized inputs.** Dawes (1979), "the robust beauty of improper linear models": unit-weighted composites beat cross-validated "optimal" weights, because the hard part is picking the right variables and signs, not tuning coefficients. So v0 is equal-weight and honest about it.
- **Every factor keeps its evidence.** The score isn't a bare number — it carries each factor's raw value, normalized value, weight, and point contribution, so the digest can say *"momentum 78: $40M round 9 days ago (+24 pts), headcount +18% (+20 pts), two new competitors (−6 pts)."* This factor-level attribution is the thing **no incumbent ships** (verified in Crunchbase Pro itself — it shows a score and teases one factor, never the full decomposition).
- **The rubric owns the number; the LLM owns the words.** The one-liner: *"The LLM writes the story; the rubric owns the score — so the score is reproducible, auditable, and can't be hallucinated."* And it frames the rubric as a v0 a learned model swaps into later, behind the same interface.

## The seven places breakage was designed out

| # | Failure it prevents | Mechanism (where it lives) | Proven by |
|---|---|---|---|
| 1 | **Hallucinated figures** | The LLM never authors a number; a post-generation fabrication validator checks every numeric token in the prose is in the computed-facts set, else falls back to the template | `test_narrate.py` — invented "999%" is rejected |
| 2 | **Spammy duplicate alerts** | Snapshot-diff dedupe; a signal has a stable id and never fires if it's in the prior run's delivered set | `test_signals.py` — same data twice → second run surfaces nothing |
| 3 | **Accidental / unwanted email** | `EmailSender` requires all three: `--send` flag + present SMTP creds + non-empty recipients, else `SendRefused`; preview is the default | `test_email_send.py` — no-flag / no-creds / empty-recipients all refused |
| 4 | **Writing to / corrupting source data** | The `DataSource` interface exposes read methods only — no write methods exist | `test_data.py` — asserts the ABC has zero write-ish methods |
| 5 | **A dead LLM/API killing the briefing** | LLM call is wrapped; on timeout/failure/fabrication it falls back to a deterministic template, so a truthful briefing always renders | `test_narrate.py` — no client → template |
| 6 | **Leaked secrets** | SMTP creds and API keys read from env only, never logged, never in config or the repo (`.gitignore` + env) | code review + `.gitignore` |
| 7 | **The mock reading as "didn't do the real work"** | `CrunchbaseSource` is a documented stub naming every real-integration concern (200 calls/min, 100-item pagination, retry/backoff, `X-cb-user-key`, periodic-not-live) | the stub is the artifact |

Add the data seam itself (mock is the default, so the paid-API dependency can't break the demo), and config validation (`ConfigError`, never a traceback), and that's the full "doesn't break" surface — each one a visible mechanism with a test, not a promise in a prompt.

## The part that makes the claim real: a spec that cleared an audit gate

Before any of the architecture above was planned, the agent's behavior was written as an **intent spec** and run through an **acceptance gate** — my published `intent-engineering` MCP server's `audit_intent_spec` (a 25-item checklist + 5 fatal anti-patterns). The gate did real work — it failed the spec twice:

- **1/25** — it refused a spec its own tooling couldn't parse. An intent spec that can't be machine-read can't gate a coding agent.
- **24/25** — it caught a `never…` constraint sitting in the *prompt* layer with no architectural enforcement — the exact anti-pattern that makes agents break under adversarial input. The fix moved the teeth into architecture (guardrails 1, 3, 4 above).
- **25/25** — it forced an explicit answer to "what does this agent do unattended at 6am on an ambiguous call?" (defer to a safe default and log; never block).

That progression — `1/25 → 24/25 → 25/25` — *is* the difference between vibe-coding and engineering: the spec is an artifact with an acceptance test, and the test gates the build. The 25/25 spec is the contract the plan and the tests are written against (full trail: `docs/02b-intent-audit.md`).

## What's deliberately not here (and why that's a feature)

The walking skeleton is one honest vertical slice. Consciously deferred, with the seams already designed in: the interactive **chat mode**, the real **`CrunchbaseSource`** client, **per-recipient** personalized digests, **M&A/IPO** events, populated **calibration-confidence**, and **scheduling**. A tight thing that works beats a broad thing that half-works — and a clean seam you can *show* an engineer is better than a bloated half-feature.

## Where it sits: the "trust engine"

This is the third piece of a coherent thread. The **Prediction Trust Card** makes a prediction defensible (leads with a hit-rate, not just a score). The **Eval Harness** scores the predictions themselves (LLM-as-judge calibrated to humans, κ 0.885). This **briefing agent** delivers explainable signals with a calibrated confidence read. All three answer the same question Crunchbase's CPO names as the product: *can you trust the number, and can you see why?*

## Honest limitations

The data is synthetic and labelled as such. The momentum rubric is a transparent **v0** — its weights aren't validated against real outcomes yet; the documented next step is a backtest against "raised next round within 12 months" (AUROC benchmark ~0.82 is achievable on Crunchbase-style data). And Crunchbase data is periodic, not live, so the agent surfaces staleness rather than implying real-time freshness. Saying this plainly is part of the trust posture, not a caveat to hide.
