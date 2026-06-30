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
Skeleton: `vcbrief/models.py` + `vcbrief/data/` + the fixture are real (smoke test green). Every other
`vcbrief/*.py` is a typed stub raising `NotImplementedError("Build per docs/03-implementation-plan.md Task N")`.
Build them in order: 1 models (done) -> 2 config -> 3 data (done) -> 4 derive -> 5 momentum -> 6 signals/snapshot
-> 7 digest -> 8 narrate -> 9 render -> 10 email -> 11 wire -> 12 README.
