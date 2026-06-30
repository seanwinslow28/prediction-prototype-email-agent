# Test Coverage Map — vcbrief

Derived from the documented intent ([`02-intent-spec.md`](./02-intent-spec.md): hard constraints, edge cases, stop rules, verification) and the build plan ([`03-implementation-plan.md`](./03-implementation-plan.md)). **Honesty note:** the build is a skeleton. Exactly **one** test exists in the repo today (the smoke test); everything else is *proposed* (specified in the plan, not yet implemented). A rule is only `existing` when a test in the repo asserts it now.

| # | Rule (source) | Expected behavior (+ deny case) | Evidence | Type | Status |
|---|---|---|---|---|---|
| 1 | Read-only data source (HC1) | Reads return typed orgs; **no write/update/delete/create method exists** on the interface | spec §Constraints; `data/base.py`; `tests/test_smoke.py::test_data_source_is_read_only_by_design` | unit | **existing** |
| 2 | Fixture integrity (plan T3) | 12 typed orgs load; watchlist lookup returns requested permalinks | `tests/test_smoke.py` | unit | **existing** |
| 3 | Score is decomposable + reproducible (HC3, V1) | `score == sum(factor contributions)`; same inputs → same score; every factor has evidence | spec §Verification; plan T5; `test_momentum.py` | unit | proposed |
| 4 | Missing momentum input → lower confidence, **not imputed** (E5) | NaN input → factor dropped, listed in `missing_inputs`, confidence ≤ medium; **deny:** never substitutes a value | spec §Edge Cases; plan T5 | unit | proposed |
| 5 | Equal-weight v0 rubric (design) | `FACTOR_WEIGHTS` all equal, sum 1.0 | research brief §2; plan T5 | unit | proposed |
| 6 | Exact dedupe across runs (HC4, V2) | Re-run on identical data surfaces nothing; a new round fires **once**; **deny:** same signal never appears in two briefings | spec §Constraints; plan T6; `test_signals.py` | unit | proposed |
| 7 | First run is a flagged baseline (E1) | No snapshot → `is_baseline=True`; **deny:** does not emit a flood of "new" signals | spec §Edge Cases; plan T6 | unit | proposed |
| 8 | LLM never authors a number (HC3, V3) | Validator: numeric tokens in prose ⊆ computed facts; **deny:** invented "999%" rejected → template fallback | spec §Constraints; plan T8; `test_narrate.py` | unit | proposed |
| 9 | LLM failure → deterministic template (E3, SR1) | No client / raising client / fabricating client → `template_narrative`; a truthful briefing always renders | spec §Edge/Stop; plan T8 | unit | proposed |
| 10 | No-movement briefing, not padding (E4) | Empty movers+events → "no notable movement" line, never filler | spec §Edge Cases; plan T8 | unit | proposed |
| 11 | Three-gate send (HC2, V4, SR3) | Send needs `--send` **and** creds **and** non-empty recipients; **deny:** any missing → `SendRefused`; default writes preview only | spec §Constraints; plan T10; `test_email_send.py` | unit | proposed |
| 12 | Empty/invalid config refused (E7) | Empty portfolio or bad email → `ConfigError`, not a traceback | spec §Edge Cases; plan T2; `test_config.py` | unit | proposed |
| 13 | Momentum threshold gates inclusion (digest) | Only scores ≥ threshold appear in movers; impossible threshold → empty | plan T7; `test_digest.py` | unit | proposed |
| 14 | Digest shape (digest) | Four sections + a signal-led subject, from computed facts only | plan T7 | unit | proposed |
| 15 | End-to-end on mock data (integration) | `run()` renders a preview, persists a snapshot; a second run is deduped; **all offline** (injected None client + FakeSMTP) | spec §Verification; plan T11; `test_run.py` | integration (deterministic) | proposed |
| 16 | Exclude wins over watchlist (E8) | A company in both `portfolio` and `exclude` is dropped (safer default) | spec §Edge Cases; plan T11 | integration (deterministic) | proposed |
| 17 | Secrets never logged/persisted (HC6) | SMTP password / API key absent from logs and rendered output | spec §Constraints | unit + manual | proposed |
| 18 | Human review of preview before send (V5) | Reviewer confirms the briefing reads correctly before any `--send` | spec §Verification | manual | manual |
| 19 | Real LLM narration is faithful | Live Claude narration passes the fabrication validator on real digests | spec §Verification | guarded live | proposed |
| 20 | Real SMTP send delivers | One real send to a test inbox succeeds | spec; demo prep | guarded live | manual |

### Existing coverage (in the repo today)
- `tests/test_smoke.py` pins rules **1, 2**: the read-only seam (no write methods on `DataSource`) and fixture integrity (12 typed orgs load, watchlist lookup). Green (`pytest -q`).

### Proposed tests (specified in the plan, not yet implemented)
Grouped by the boundary they defend — each is a deterministic **unit** test unless noted:

- **No-fabrication boundary** (rules 3, 8, 9): `test_momentum.py` (decomposable + reproducible score), `test_narrate.py` (validator rejects invented numbers; every failure mode → template). *Assert:* prose numbers ⊆ computed facts. *Negative:* "grew 250%" with 250 not in facts → `False` → template.
- **No-noise boundary** (rules 6, 7): `test_signals.py`. *Assert:* identical data twice → second `signals == []`; a new round fires once then never again. *Negative:* a delivered signal id is never re-emitted.
- **No-unwanted-send boundary** (rule 11): `test_email_send.py`. *Assert:* all three gates present → sends. *Negative (×3):* no flag / no creds / empty recipients → `SendRefused`, transport untouched.
- **Input-integrity boundary** (rules 4, 12): `test_momentum.py` missing-input case; `test_config.py` empty-portfolio + bad-email. *Negative:* never imputes; never raises a raw traceback.
- **End-to-end wiring** (rules 13–16): `test_digest.py` (threshold + shape), `test_run.py` (offline pipeline + dedupe + exclude). Type: deterministic integration.
- **Guarded-live** (rules 19, 20): real Claude narration + real SMTP — **opt-in only**, never in default CI.

### Recommended CI gate (suggestion — approve before applying)
Run the deterministic local set on every PR; keep guarded-live opt-in; gate `main` on green.

```yaml
# .github/workflows/test.yml  — SUGGESTED, not applied
name: test
on: [pull_request]
jobs:
  pytest:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: pip install -e ".[dev]"
      - run: pytest -q          # unit + deterministic integration only; no network, no keys
```
Branch protection: require the `pytest` status check to pass before merge to `main`. Guarded-live tests (real Claude, real SMTP) live in a separate `workflow_dispatch` job behind repository secrets — manual/scheduled, **never blocking**.

### Gaps — documented in the spec but with no test (and no skeleton code yet)
Ranked by what crossing the boundary exposes:

1. **DataSource failure → retry/backoff → halt** (E2, SR4). The spec promises retry-then-halt; `MockSource` can't fail and the retry logic isn't built. **Exposure:** a real-API outage could silently yield a partial briefing. *Backlog: add a failing `DataSource` test-double + the retry wrapper when `CrunchbaseSource` lands.*
2. **>30% missing inputs → flag low-confidence for human review** (SR5). Escalation not built. **Exposure:** a thin-data run could ship as if confident.
3. **Corrupt/unreadable snapshot → halt delivery** (SR2). No test for a malformed snapshot file. **Exposure:** dedupe could silently break → duplicate or false-new signals.
4. **Stale-data surfacing** (E6). `updated_at` exists on the model but the digest doesn't surface staleness. **Exposure:** implies freshness the periodic data doesn't have.
5. **Bounded cost/turns** (HC6). `max_turns`/`max_budget_usd` are config values, not yet asserted (e.g., "run makes ≤1 narration call"). **Exposure:** a loop could over-spend.

Gaps 1–3 and 5 are the deferred-robustness items (P1/P2 in the PRD); 4 is a small, cheap add. None are masked as covered — that honesty is the point of the map.
