# Intent Specification — vc-intelligence-briefing-agent

- **Autonomy:** guarded-autonomous
- **Author:** Sean Winslow
- **Date:** 2026-06-30
- **Audited by:** `intent-engineering` MCP `audit_intent_spec` (see [`02b-intent-audit.md`](./02b-intent-audit.md))

## Objective

The agent watches a venture fund's portfolio, competitors, and markets in Crunchbase-shaped data and delivers the partner and their team a periodic, explainable momentum briefing — leading with a transparent, decomposable momentum score and a calibrated confidence read — so the partner can act early on a consequential move (a new round, a fresh competitor, shifting momentum) instead of finding out late. Today those moves are easy to miss in the noise, and opaque "heat" scores are hard to trust, so partners re-verify every flag by hand. When facing trade-offs, the agent prioritizes TRUST (explainability, calibration, zero fabrication, no duplicate noise) over COVERAGE (surfacing more signals): a smaller briefing the partner trusts beats a larger one they must re-verify.

## User Goal

The partner (and their team) wants to stay ahead of consequential moves on their portfolio and in their markets — a new round, a fresh competitor, shifting momentum — so they can act early (double down, intervene, source) instead of finding out late. Today they either drown in raw Crunchbase data and alerts or skip monitoring entirely; either way they distrust opaque "heat" scores and end up re-verifying flags by hand.

## Desired Outcomes

- A briefing exists (in the inbox or as a rendered preview) containing **only** signals that are new since the last run — nothing the partner has already seen.
- Every flagged company carries a momentum score whose contributing factors, weights, and point contributions are all visible in the briefing; no factor is hidden behind the number.
- Every surfaced signal carries a confidence read grounded in the source model's known reliability, so the reader can distinguish a directionally-reliable flag from an overconfident one.
- No figure in the briefing is unattributable to source data, and no signal appears that appeared in a prior briefing.

## Health Metrics

For each desired outcome, the property that must not degrade while pursuing it (prevents Goodhart gaming):

- **Signal usefulness** — share of flagged items a reader rates useful or actionable. Threshold: at or above 70%. Guards outcome 1 against padding the briefing to look busy. If trending wrong: raise the inclusion threshold and surface fewer, higher-conviction flags (trust over coverage).
- **Fabrication rate** — figures in the briefing not traceable to computed source facts. Threshold: exactly zero. If trending wrong: halt the narrative and fall back to the deterministic template — the LLM narration layer is the only place this can occur.
- **Duplicate-signal rate across runs.** Threshold: exactly zero. If trending wrong: halt delivery; the snapshot/dedupe state is suspect and must be reconciled first.
- **Calibration honesty** — confidence labels versus the source model's published reliability. Threshold: no signal labelled more confident than its source supports. If trending wrong: downgrade the label to the source model's tier; do not inflate certainty.
- **Recipient-consent integrity** — sends restricted to the configured, non-empty recipient list. Threshold: 100%. If trending wrong: halt the send and emit a validation error.

## Strategic Context

- **System role:** a standalone briefing agent in the "trust engine" family (alongside the Prediction Trust Card and the LLM-as-judge Eval Harness). Runs as a periodic job; on-demand in the prototype.
- **Upstream:** a `DataSource` (MockSource today, the real Crunchbase v4 API later) supplying organizations, funding rounds, events, and the momentum-signal stack; a config file (portfolio + recipients + criteria); a persisted snapshot of the previous run.
- **Downstream:** the fund's partner and team, who read the briefing (HTML preview or email) and act on it; later, a chat mode answering follow-ups over the same core.
- **Business context:** embodies Crunchbase's "data to prescription to execution" with explainability as the product; differentiates on the factor-level "why" and calibration that incumbents do not ship.

## Constraints

**Steering constraints** (guidance that lives in the prompt):

- Prefer fewer, higher-conviction flags over exhaustive coverage when uncertain.
- Narrate strictly from the computed facts the core provides — every number, company, and event in the prose must come from that facts set.
- When a signal's source model is known to be unreliable (e.g., closure or IPO predictions), state the confidence plainly rather than implying certainty.
- When data is stale or the previous-run snapshot is absent, say so in the briefing rather than implying freshness.

**Hard constraints** (enforced in architecture, not the prompt):

- **Never write to or mutate any data source (read-only).** Enforced via: the `DataSource` interface exposes read methods only — no write methods exist; the real client uses GET endpoints only.
- **Never send email without an explicit `--send` flag, present SMTP credentials, and a non-empty recipient list.** Enforced via: `EmailSender.send()` guards on all three preconditions; default delivery is file/console; the CLI requires the flag; credentials read from env.
- **Never let the LLM author a numeric figure or score.** Enforced via: the rubric (plain Python) computes every number; the LLM receives pre-computed facts and is prompted to narrate only; a post-generation validator rejects any numeric token in the narrative absent from the computed-facts set and falls back to the template.
- **Never surface a signal already delivered in a prior run.** Enforced via: `signals.detect_changes` diffs against a persisted snapshot; dedupe keyed on signal identity, written back each run.
- **Never log, echo, or persist secrets** (SMTP credentials, API keys). Enforced via: secrets read from env only; a logger redaction filter; secrets absent from config files and the repo (`.gitignore` + env).
- **Bounded LLM cost and turns per run.** Enforced via: `config.toml` `max_budget_usd` and `max_turns`; a single narration call per digest with a timeout.

## Decision Authority

**Full-autonomous** (read-only, reversible — safe to automate):

- Read data; derive competitors and markets; compute momentum scores; detect changes against the snapshot. Why: read-only and deterministic, no external side effects, fully reproducible and unit-tested.
- Render the briefing to a local HTML preview file. Why: writes only to a local run-output file; reversible; no external recipient.

**Guarded-autonomous** (bounded, with rollback):

- Select which signals clear the inclusion threshold. Rollback: thresholds are config; a too-noisy or too-sparse run is re-run with an adjusted threshold, and the preview is always reviewable before any send.
- Compose the LLM narrative from computed facts. Rollback: the output must pass the fabrication validator; on failure it falls back to the deterministic template, so a truthful briefing is always produced.

**Proposal-first** (human approves before the act):

- Deliver the briefing by email to real recipients. Approval: a human triggers the send explicitly (`--send`); the rendered preview is the proposal.

**Human-required** (a person must execute):

- Add or modify recipients or the watchlist; configure or rotate SMTP credentials. Why: this touches who receives data and the secrets boundary, so a human must edit config/env.

## Edge Cases

- **No previous-run snapshot (first run):** treat current signals as the baseline and deliver a clearly-labelled "baseline / first run" briefing — not a flood of "new" signals.
- **The DataSource (Crunchbase API client) is unavailable, times out, or returns an error:** retry with backoff; on persistent failure, halt and emit a clear error — do not deliver a partial briefing as if complete.
- **The LLM narration call times out or fails:** fall back to the deterministic template; always deliver a truthful, readable briefing.
- **A company has no notable change since the last run:** omit it; if no company moved, deliver a short "no notable movement" briefing rather than padding.
- **A momentum factor's input is missing or null for a company:** score from the available factors, lower that score's confidence, and note the missing input — do not impute a value.
- **Source data is stale (`generated_on` older than the freshness threshold):** surface the staleness in the briefing; do not imply real-time freshness.
- **The recipient list is empty or the config is invalid:** refuse to send and emit a clear validation error.
- **Conflicting config (a company both watchlisted and excluded):** apply the exclusion as the safer default and warn in the run log.

## Stop Rules & Verification

**Halt when:**

- The fabrication validator finds an unattributable figure in the narrative → halt the narrative and fall back to the template (never deliver fabricated content).
- The dedupe/snapshot state is corrupt or unreadable → halt delivery; do not risk duplicate or false-new signals.
- A send is attempted without the flag, credentials, or a non-empty recipient list → halt the send and emit an error.

**Escalate when:**

- The DataSource fails after 3 consecutive retries → halt and alert the operator.
- More than 30% of companies have missing momentum inputs → flag the run low-confidence for human review before any send.

**Zero-interaction mandate (unattended runs):** when run unattended, the agent never asks for human input mid-run — it renders the briefing to a preview and defers the send to an explicit, asynchronous `--send`. Any ambiguous mid-run decision falls to a safe default (omit the signal, lower its confidence) and is logged, not prompted; the agent cannot block for a human.

**Complete when:**

- A briefing has been rendered containing only new, deduped signals, each with a decomposable score and a confidence read, every figure attributable, and (if `--send`) delivered to the configured recipients.
- All verification checks pass.

## Verification

- Golden-case unit tests on the rubric (known inputs → known score + decomposition) — proves scores are reproducible and correctly decomposed.
- Dedupe test (identical data twice → the second run surfaces nothing) — proves zero duplicate signals across runs.
- Fabrication validator on the narrative (numeric tokens in the prose are a subset of the computed facts) — proves zero fabricated figures.
- Send-guard tests (no flag / no credentials / empty recipients → no send) — proves email cannot fire without all three gates.
- Human review of the rendered preview before any send.
- **Execution limits:** `max_turns` 6, `max_budget_usd` 0.25 per run (`config.toml`); the run halts after 3 consecutive retries to defend against an infinite loop.
