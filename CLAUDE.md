# CLAUDE.md — crunchbase-prototype-playground

A spec-first prototype: the **VC Intelligence Briefing Agent** (`vcbrief`). An agent that watches a
fund's portfolio/competitors/markets in Crunchbase-shaped data and emails an explainable momentum
digest. Synthetic data only. Interview artifact for the Crunchbase Full-Stack PM (Investor & Internal
Platforms) panel.

## Read first
1. `docs/02-intent-spec.md` — the 25/25 audited intent spec. **This is the contract.** Honor its hard
   constraints, edge cases, and stop rules.
2. `docs/03-implementation-plan.md` — the test-first build plan. **Execute this task-by-task.**
3. `docs/00-research-brief.md` / `docs/01-prd.md` — the why.

## Build discipline (non-negotiable)
- **TDD** — for each plan task: write the failing test, watch it fail, implement minimally, watch it
  pass, commit. Use the `superpowers:subagent-driven-development` skill.
- **The rubric owns every number; the LLM only narrates.** A fabrication validator enforces it.
- **Read-only data seam; three-gate send guard.** Never weaken these — they are the spec's teeth.
- **Tests stay offline** — agent runners (LLM, SMTP) are injected and mocked; no network, no keys.
- Run from repo root: `pytest -q`.

## Current state
V1 complete — the full P0 vertical slice is built and green (`pytest -q`, offline). All of `vcbrief/*.py`
is implemented: models, config, the read-only `DataSource` seam, `derive`, the momentum rubric,
signals + snapshot dedupe, digest assembly, LLM narration behind a fabrication validator, HTML render,
and the three-gate guarded send, wired end-to-end behind the CLI.

On top of that P0 sits the **Action + Calibration** layer (`vcbrief/prescribe.py`, `docs/08-followup-action-calibration.md`):
each flagged company carries a recommended action (double down / intervene / source) and a calibration
read (reliable / directional / verify). It is pure and deterministic — the rubric still owns every number,
the LLM still only narrates. This is the follow-up upgrade; the deferred V2 is listed in `docs/08`.
