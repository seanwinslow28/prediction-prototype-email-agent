# Product Requirements Document: VC Intelligence Briefing Agent

**Author**: Sean Winslow
**Date**: 2026-06-29
**Status**: Draft (for review)
**Context**: Prototype for the Crunchbase Full-Stack PM (Investor & Internal Platforms) panel round. Builds on the live brainstorm with CPO Ketaki Rao; grounded in [`00-research-brief.md`](./00-research-brief.md).

---

## 1. Executive Summary

A briefing agent that watches a venture fund's **portfolio, competitors, and markets** in Crunchbase-shaped data and emails the partner *and their team* a periodic digest. The digest leads with an **explainable momentum score** — "this company is heating up, and here's the evidence" — not a raw data dump. Every flagged signal decomposes into the facts that produced it, with a confidence read. It is the investor-facing embodiment of Crunchbase's strategy: *from data to prescription to execution, with explainability as the product.*

## 2. Background & Context

VCs are drowning in data and starved for signal. Crunchbase already ships a Growth Score and Heat Score on every company, plus seven prediction models — but, as confirmed in Crunchbase Pro itself, the score sits next to a trend arrow and a single teaser "contributing factor," partly paywalled. **No incumbent** (Crunchbase, PitchBook, Affinity, Specter, Harmonic, Tracxn) ships a transparent, factor-level *why* behind the number — the market is "a black-box score wrapped in a named-signal feed" (see research brief §1).

That gap is the opportunity, and it maps directly onto Rao's stated lens (explainability as a feature; data → prescription → execution) and onto the candidate's existing "trust engine" work (the Prediction Trust Card and the LLM-as-judge Eval Harness). The research also validates the core design choice: a transparent weighted rubric is not just convenient, it is the literature's recommendation for high-stakes scoring (Dawes 1979; Rudin 2019), and LLM-generated scores are non-reproducible.

This prototype deliberately demonstrates a *process*, not just a feature: spec-first, intent-audited, test-driven — "we plan an agent like this, we don't vibe-code it, so it doesn't break."

## 3. Objectives & Success Metrics

**Goals**
1. Surface genuinely notable, *explainable* momentum on a fund's portfolio + markets, so a partner learns of an important move from the digest before they'd have found it manually.
2. Earn trust through transparency *and calibration*: every flagged signal decomposes into its contributing factors, weights, and a **confidence read** grounded in Crunchbase's published precision/recall — auditable, never a black box.
3. Stay useful, not spammy: never surface the same signal twice; lead with what changed and why it matters.
4. Demonstrate an un-breakable build: a clean data seam, guardrails, and a test suite that prove the agent degrades gracefully instead of failing.

**Non-Goals** (explicitly out of scope)
1. **No live Crunchbase API key** — the paid/enterprise API is mocked behind a seam; swapping in the real client is a one-class change, not a rewrite.
2. **No black-box / ML-learned score in v1** — the momentum score is a transparent rubric by design; a learned model is a future swap behind the same interface.
3. **No live email dependency for the demo** — the digest renders to an HTML preview by default; a real send is an optional, configured, on-demand path.
4. **No scheduling/cron, no chat mode, no per-recipient routing in the skeleton** — these are designed-for seams, deferred to later phases.
5. **Not a CRM or a deal-flow pipeline** — this is a monitoring/briefing agent, not a system of record.

**Success Metrics**

| Metric | Current | Target | Measurement |
|---|---|---|---|
| Perceived signal usefulness (product) | n/a | ≥70% of digest flags rated "useful/actionable" by a partner | Thumbs up-rate per flagged item |
| Time-to-awareness of a portfolio event | days (manual) | within one digest cycle | Event announced_on → digest surfaced |
| Repeat-signal noise | n/a | 0 duplicate signals across runs | Snapshot-diff dedupe (tested) |
| Hallucinated figures | n/a | 0 | LLM never authors a number; rubric owns it (tested) |
| Demo reliability | n/a | Digest renders on every run; suite green | `make test` + render on sample data |
| On-demand real send | n/a | 1 successful send to Sean's inbox | Manual pre-interview verification |

### 3.1 Validation posture & key risks (from red-team)

- **The explainability bet is a hypothesis, not a fact.** Incumbents tease one contributing factor and Crunchbase publishes model accuracy, so the headline differentiator is validated by *discovery*, not asserted. Lead with the question — *"when you get a momentum flag, do you act on it or verify it first?"* If users want coverage/accuracy over transparency, the rarer, more defensible angle is the **calibration** read (confidence per signal), surfaced the same way.
- **The rubric must not be circular.** Mock signals are seeded from real public facts, never reverse-engineered to flatter the score; the rubric ships labeled as a transparent **v0** with a documented validation path (backtest against "raised next round within 12 months", AUROC ~0.82). Reproducible ≠ correct — say so out loud.
- **The seam must read as rigor, not avoidance.** The `CrunchbaseSource` stub documents every real-integration concern (rate limits, pagination, retry, auth, freshness) so "mock data" demonstrates understanding of the real API, not a dodge.
- **Protect the "doesn't break" thesis above all.** The demo is gated on the deterministic preview; the live send is a bonus, shown only if it's rock-solid in pre-demo testing.

## 4. Target Users & Segments

- **Primary — the General Partner / investor** (the persona Ketaki role-played). Watches a concentrated portfolio + a few markets; time-poor; wants to be *ahead* of moves on their companies and competitive entrants in their thesis areas; distrusts opaque scores.
- **Secondary — the fund's team** (associates/analysts, other partners). Receive the same digest; in a later phase, each with a personal filter (e.g., the fintech partner only wants fintech-infra momentum).
- **Internal lens (why Crunchbase cares):** this is exactly the investor-facing, prediction-explainability + feedback-loop product the role's charter names — and a template for the kind of AI-assisted internal tool the team builds.

**Demo persona:** *Cedarbridge Ventures*, a fictional early-stage fund (AI-infra / cybersecurity / fintech-infra), portfolio of ~5 companies seeded with real public funding facts + clearly-labeled synthetic momentum signals, engineered to show range (one heating up, one cooling, one with a fresh competitor).

## 5. User Stories & Requirements

**P0 — Must Have (the walking skeleton)**

| # | User Story | Acceptance Criteria |
|---|---|---|
| 1 | As the firm, I configure a watchlist (portfolio companies) + recipients, so the agent knows what to watch and whom to brief. | Config file (portfolio + recipients + criteria) is loaded and **validated** with clear errors, never tracebacks; empty/invalid config is rejected safely. |
| 2 | As a developer, I read all data through one seam, so the real Crunchbase API drops in later without upstream changes. | `DataSource` interface; `MockSource` returns Crunchbase-shaped objects (uuid/permalink, enum bands, the momentum stack); a `CrunchbaseSource` stub documents the one-class swap **and every real-integration concern** (200 calls/min rate limit, 100-item card pagination, retry/backoff, `X-cb-user-key` auth, periodic-not-live freshness) so the seam reads as rigor, not avoidance. |
| 3 | As the agent, I derive competitors + markets from the data, so the firm lists only its portfolio. | `competitors_for()` / `markets_for()` derive from shared categories/sectors; deterministic + unit-tested. |
| 4 | As a partner, I see an **explainable momentum score** per company, so I trust the flag. | Transparent weighted rubric → 0–100 score; output carries every factor's raw evidence, weight, and point contribution; reproducible (golden tests); the LLM never computes the number. Mock signals seeded from **real public funding facts** (not reverse-engineered to flatter the score); ships labeled a transparent **v0** with a documented validation path (backtest factor selection/signs against "raised next round within 12 months", AUROC ~0.82). |
| 5 | As a partner, I only hear about what's *new*, so the digest isn't noise. | Snapshot-diff detects new funding/events/competitors vs last run; dedupe guarantees a signal never appears twice (tested). |
| 6 | As a partner, I get a readable brief, not a table. | Digest assembled in sections (Momentum movers → New events → Competitive watch → Market pulse); LLM writes the prose **from computed facts**, with a deterministic template fallback so it always renders. |
| 7 | As a partner + team, I receive the digest as an email I can read. | HTML render (Crunchbase-native design) → preview file by default; `EmailSender` with file/console default and an **on-demand SMTP send** that refuses cleanly without creds or recipients. |
| 8 | As the operator, I trust it not to break. | Retries/backoff/timeout + typed errors on outbound calls; LLM-call timeout → template fallback; secrets from env only, never logged; idempotent runs. |

**P1 — Should Have**

| # | User Story | Acceptance Criteria |
|---|---|---|
| 9 | As a partner, each signal shows a **confidence read**, so I know reliable vs overconfident. | Per-signal confidence framed on Crunchbase's published precision/recall (e.g., funding high, closure low). |
| 10 | As a team member, I get a **personalized** digest. | Per-recipient filters (sector/threshold) on the recipient config seam. |
| 11 | As a partner, I can **ask follow-ups**. | Chat mode (LLM + tools over the same core) for interactive questions. |
| 12 | As the firm, I run against **real Crunchbase data**. | `CrunchbaseSource` implements the seam against the v4 API with rate-limit awareness. |
| 13 | As a partner, I see **M&A / IPO / exit** events. | Folded into the event pipeline (ride the same detection). |

**P2 — Nice to Have / Future**

| # | User Story | Acceptance Criteria |
|---|---|---|
| 14 | Scheduled delivery (daily/weekly cron). | Pluggable scheduler; out of skeleton scope. |
| 15 | Learned momentum model replaces the rubric. | Same scoring interface; validated against the rubric baseline. |
| 16 | Slack / other delivery channels. | New delivery adapter on the existing seam. |

## 6. Solution Overview

One Python package, a **shared deterministic core**, two consumers — the C-hybrid locked with Ketaki.

- **Core (no LLM):** `data/` (the `DataSource` seam) → `derive/` (competitors, markets) → `signals/` (event detection vs snapshot **+** the momentum rubric).
- **Momentum engine (the hero):** a transparent weighted rubric over standardized leading indicators (headcount/hiring growth, funding recency + last-round size, stage-progression timing, with sector inflow + competitor density as context/penalty modifiers). Equal weights on standardized inputs to start (Dawes); every factor's contribution is retained so the score is fully decomposable. **The LLM narrates the why; the rubric owns the number.**
- **Digest (mode A):** detect + score → LLM writes the briefing from computed facts → deterministic template fallback.
- **Chat (mode B):** deferred; the seam (core functions exposed as tools) is designed in.
- **Delivery:** HTML render (reuses the Crunchbase-native design system from the Trust Card / Eval Harness) → preview file; `EmailSender` adapter (file/console default; on-demand SMTP).
- **Guardrails (the "doesn't break" story, made visible):** the data seam, retries/backoff/timeout, config validation, snapshot-diff dedupe, env-only secrets, no-send safety, and a deterministic fallback — every deterministic path golden-tested.
- **Process guardrail:** the agent's behavior is captured in an **intent spec that clears an audit gate** (the intent-engineering MCP) before any build code is written.

## 7. Open Questions

| Question | Owner | Resolution |
|---|---|---|
| Exact rubric weights + normalization (percentile vs winsorized z-score)? | Sean | Start equal-weight + percentile; tune only with held-out validation (P1). |
| Real-send transport — Gmail SMTP vs SendGrid? | Sean | SMTP to Gmail for the on-demand demo path; SendGrid as a P1 adapter. |
| Final persona companies (real vs fictional)? | Sean | Fictional fund + real public companies w/ labeled-synthetic scores; lock during skeleton. |
| Expose calibration confidence in the skeleton or defer to P1? | Sean | Design the field in; populate in P1 unless trivial. |

## 8. Timeline & Phasing

- **Phase 0 — Spec + skeleton (this session).** Research brief → PRD → audited intent spec → implementation plan → runnable skeleton (typed seams, config schema, failing test stubs) + the explanation doc & demo script. *Deliverable: a fully-fleshed plan + skeleton Sean carries into Claude Code.*
- **Phase 1 — Walking skeleton (Claude Code, test-first).** The thin end-to-end vertical slice: MockSource → derive → momentum rubric → event detection → digest (LLM + fallback) → HTML preview → on-demand send. Green suite.
- **Phase 2 — Breadth.** Per-recipient filters, M&A/IPO events, calibration confidence, chat mode, the real `CrunchbaseSource`, scheduling.
