# Follow-up upgrade — Action + Calibration layer

- **Status:** built (spec-first, test-driven), on top of the P0 walking skeleton
- **Author:** Sean Winslow
- **Why this doc exists:** the panel asked "what would you add, and how did you decide?" This is the one upgrade I chose to build, and the reasoning. Everything else stays a prioritized V2 (below) — the discipline is the point.

## The gap this closes

The V1 tells a partner a company is *heating up* and shows the decomposed *why*. It stops there. A partner does not read a briefing to learn a score — they read it to decide what to **do**, and to know how much they can lean on that decision when they defend it to their IC. Two things were missing:

1. **No prescription.** Heat with no recommended move is still homework. Crunchbase's own arc is data → *prescription* → execution; the V1 stopped at data.
2. **"Confidence" was really data-completeness, not calibration.** The V1's confidence label is derived from missing inputs. The intent spec promised a read grounded in *reliability* — the exact idea the Trust Card and Eval Harness exist to serve. That thread wasn't visible inside the agent.

## What the layer does

For every flagged company the briefing now carries a **recommended action** and a **calibration read**.

- **Action** — one of *Double down* (a portfolio company compounding: recent round, growing headcount), *Intervene* (a portfolio company with a cooling or contradictory signal — e.g. high heat but contracting headcount), or *Source* (a high-momentum company adjacent to the portfolio that the fund doesn't own yet).
- **Calibration read** — *Reliable* (complete inputs, a recent dated event — safe to act), *Directional* (solid but softening or aging — corroborate), or *Verify* (thin or self-contradictory evidence — treat as a lead, not a call).

The showcase case is a portfolio company wearing a high heat score whose headcount is contracting: the surface says "hot," the calibration says "verify," and the action says "intervene, don't double down." That single card is *calibrate, don't suppress* operating inside the agent.

## The honesty boundary (important)

The synthetic fixture has no real predictive track record, so this prototype does **not** invent a hit-rate. The calibration tier here is **evidence quality** — input completeness, event freshness, and internal contradiction — computed deterministically. In production, that tier is exactly where the **Eval Harness's per-segment hit-rate** feeds in and the **Trust Card's** calibration state renders. The label is the seam; the number behind it is the other two prototypes' job. Saying that plainly is the trust thesis, not a caveat.

## How it preserves the guardrails

- **The rubric still owns every number; the LLM still only narrates.** Actions and calibration tiers are computed in plain Python (`prescribe.py`); the narrator receives them as facts. No numeral is introduced into the action or calibration prose that isn't already in the computed digest, so the fabrication validator holds unchanged.
- **Read-only seam, three-gate send, snapshot dedupe** are untouched — this is a pure, additive scoring/render layer.
- **Deterministic** — same inputs, same prescription (golden-case tested), same as the momentum rubric.

## Design

- `prescribe(org, score, *, is_portfolio) -> Prescription` — pure function; `Prescription` is a typed model (`action`, `action_label`, `rationale`, `trust`, `trust_label`, `trust_why`).
- `sourcing_leads(portfolio, universe, *, limit)` — ranks non-portfolio universe companies that overlap portfolio categories by momentum, capped.
- `assemble_digest` attaches a prescription to each mover and adds a `sourcing_leads` section; the template renders the action + calibration chips, the sourcing leads, and the previously-computed-but-unrendered `market_pulse`.

## Tests

- `test_prescribe.py` — golden cases: healthy portfolio riser → double_down / reliable; high-heat-but-contracting → intervene / verify; missing input → verify; non-portfolio → source; determinism.
- `test_digest.py` — movers carry action + trust fields; sourcing leads are non-portfolio, ranked, capped; market_pulse present.
- `test_render.py` — the action label, the calibration label, and the Market pulse / Sourcing leads headings render.

## Deliberately deferred (the prioritized V2)

Ordered by what a VC would feel first, not by what's easy:

1. **Competitor-threat signals** — fire when a *rival* of a portfolio company raises, not just when your own company moves. Defense, not only offense.
2. **Per-fund thesis fit** — rank by the fund's stage/sector/geography/check-size criteria, so the briefing is theirs, not generic heat.
3. **Usefulness feedback loop** — a one-tap useful/not that tunes the inclusion threshold. This is the Eval Harness idea pointed back at the agent itself.
4. **Source drill-down** — every flag links to the underlying Crunchbase entity so the partner can defend it to the IC in one click.
5. **Chat follow-up** — answer "why is this hot?" over the same read-only core.

The reason to ship the Action + Calibration layer first: it's the smallest change that turns a *report* into a *recommendation*, and it's the one that makes the trust thread visible inside the product instead of only in its siblings.
