# Research Brief — VC Intelligence Briefing Agent

**Purpose.** Evidence base for the prototype: a "VC intelligence briefing agent" that watches a fund's portfolio, competitors, and markets in Crunchbase-shaped data and emails the partner + team a periodic digest led by an explainable momentum score. Compiled 2026-06-29 from a 5-angle deep-research pass + a live look at Crunchbase Pro. Every load-bearing claim carries a source; confidence is flagged where it matters.

---

## 1. The market gap = explainability (our differentiator)

Every serious VC/private-market intelligence tool ships a signal/momentum score; **none ships a transparent, factor-level "why."**

| Tool | What it offers | Explainability |
|---|---|---|
| **Crunchbase Predictions** | Growth Score & Heat Score (0–100, w/ quarter delta + trend); 7 prediction models (funding, growth, acquisition, IPO, closure, layoff) with probability tiers; **publishes per-model precision/recall** | Deepest disclosed methodology, but per-company "why" is a one-line teaser, partly paywalled |
| **PitchBook VC Exit Predictor** | Acquire/IPO/no-exit classifier (~75% acc, trained on ~46K outcomes); Opportunity Score (0–100) | Methodology documented; per-company breakdown thin |
| **Affinity** | Customizable growth scores (web traffic, hiring, leadership) + relationship-intelligence | Explains the *intro path*, not the score internals |
| **Specter** | Named signal events (Headcount Surge, Web Traffic Momentum, Recent Funding) | Names the triggering signal; weighting undisclosed |
| **Harmonic.ai** | AI-native discovery, real-time momentum signals | Scoring internals not disclosed (closest to black box) |
| **Tracxn** | 0–100 percentile vs 1M+ peers; named tiers (Soonicorn) | Explainable by construction (percentile); weights undisclosed |
| **Grata + SourceScrub** (Datasite, 2025) | User-defined rules-based scoring + agentic search | Explainable because the *user* sets the rule |

**Synthesis.** Three explainability patterns exist — named-signal feeds, rules/percentile, and disclosed-model — but **no incumbent offers factor-level attribution** ("score is high *because* headcount +40% (28 pts) and a top-tier round closed 11 days ago (22 pts)"). The 2025 finance trend pushes hard toward mandatory explainability ([CFA Institute, Explainable AI in Finance, 2025](https://rpc.cfainstitute.org/research/reports/2025/explainable-ai-in-finance)) — a gap, not a solved problem.

**Confirmed live in Crunchbase Pro (NinjaOne profile, 2026-06-29):** the header shows `Growth Score 96 ↓-3pts`, `CB Rank 120 ↑`, `Heat Score 88 ↑+10pts`; the Predictions panel shows Growth Insight ("Growing"), Growth Prediction (95, "Very Likely"), Funding/Acquisition/IPO Predictions (gauges + tiers), each "updated Apr 4 2026", and a **"Top Contributing Factors"** line that is a single teaser factor (e.g. "Recently Raised Funding"), sometimes circular, partly paywalled. **The full weighted decomposition is exactly what they do not show.**

**Implications for the build**
1. Table stakes: a 0–100 momentum score + named, dated signal events, shaped like Crunchbase's own fields.
2. **Differentiator: full factor attribution** — every contributing signal, its weight, its point contribution. The one thing no incumbent ships.
3. **Differentiator: calibration honesty** — Crunchbase publishes precision/recall (funding 95%/99%, growth 68%/81%, **closure only 18%/40%**); flag confidence per signal, surface "directionally reliable vs overconfident." This is the Trust Card / Eval Harness DNA.
4. **Differentiator: decay-aware freshness** — "calibrated N days ago"; Crunchbase scores use time-decay and the data is periodic, so a staleness cue is defensible.

---

## 2. Which signals predict, and how to score them defensibly

**Evidence-ranked leading indicators** (for a deterministic momentum score):

- **Headcount / hiring growth — HIGH, most consistently cited.** Employee count is a SHAP-validated predictor; Crunchbase's own Growth Score is built from funding, headcount, market share, customer growth, product usage. *Caveat:* headcount growth and funding are not a clean linear proxy. ([arxiv 2510.09465](https://arxiv.org/abs/2510.09465), [Crunchbase Growth Score FAQ](https://support.crunchbase.com/hc/en-us/articles/46180336353043-Interpreting-Growth-Scores-FAQ))
- **Funding recency + last-round size — MODERATE-HIGH.** "Last raised amount" and "total funding" are top SHAP features; an interpretable model on a Crunchbase panel predicts *next funding within 12 months* at AUROC 0.817. ([Springer 2024](https://link.springer.com/article/10.1186/s13731-024-00436-x), [arxiv 2510.09465](https://arxiv.org/abs/2510.09465))
- **Stage-progression timing — HIGH (and regime-dependent).** Seed→Series A graduation collapsed from ~55% (pre-2020) to **16% (2024 cohort)**, with the seed→A clock now >2 years. A *slowing* inter-round clock is a **negative** momentum signal today. ([Crunchbase News, 2026](https://news.crunchbase.com/seed/data-bigger-deals-longer-seriesa-2026))
- **Web traffic / app momentum — MODERATE.** Core to production VC platforms (EQT Motherbrain, InReach) but evidence is vendor/practitioner, not peer-reviewed. Treat as secondary.
- **Founder/team — SPLIT.** Prior-exit is durable (~30% vs ~21% success); **elite-school/FAANG is weak-to-negative** and a bias liability — only larger founding-team size is robustly positive. Encode *prior-exit + team size only.* ([NY Fed](https://www.newyorkfed.org), [arxiv 2512.13755](https://arxiv.org/html/2512.13755v1))
- **Sector capital inflow — WEAK/AMBIGUOUS** and **competitor density — INDIRECT.** High inflow signals crowding/overfunding risk more than per-company momentum. Use as **context/penalty modifiers, not additive boosters.**

**Rubric design & validation best practice**
- **Canonical pipeline:** normalize → weight → aggregate → **sensitivity analysis** (weighting is the largest source of ranking uncertainty). ([OECD/JRC Handbook on Constructing Composite Indicators](https://www.oecd.org/sdd/42495745.pdf))
- **Equal weights are robust and often beat "optimized" weights** — Dawes (1979), "the robust beauty of improper linear models": a unit-weighted composite correlated .48 with the criterion vs .38 for cross-validated optimal regression. **The hard part is choosing the right variables and their signs, not tuning weights.** Precondition: standardize inputs, enter each with the correct sign.
- **Interpretable > black-box for high-stakes scoring** — Rudin (Nature Machine Intelligence 2019): design inherently interpretable models, don't bolt SHAP/LIME onto a black box. ([nature.com/articles/s42256-019-0048-x](https://www.nature.com/articles/s42256-019-0048-x))
- **LLM-generated scores are non-reproducible** (sensitive to temperature/sampling even at temp 0). A deterministic rubric is reproducible + auditable by construction. ([arxiv 2412.12509](https://arxiv.org/abs/2412.12509))

**Implications for the momentum engine**
1. Lead with the three best-evidenced signals: **headcount/hiring growth, funding recency + last-round size, stage-progression timing.**
2. **Equal weights on standardized inputs to start** (percentile / winsorized z-score normalization); only deviate with held-out validation.
3. Encode founder signal narrowly (prior-exit + team size); drop FAANG/elite-school.
4. Sector inflow + competitor density = **context/penalty modifiers**.
5. Validate with **discrimination + calibration** (backtest "raised next round within 12 months", AUROC benchmark ~0.82) and a **weight-sensitivity analysis**. Keep every sub-score visible so the total is decomposable.

---

## 3. Crunchbase data model — the schema we mirror

Source: official v4 OpenAPI specs at [data.crunchbase.com](https://data.crunchbase.com/docs/using-entity-lookup-apis), verified field-by-field.

**organization** (key fields): `uuid`, `identifier` (EntityIdentifier), `permalink`, `name`, `short_description`, `categories[]` / `category_groups[]`, `num_employees_enum` (banded: `c_00001_00010` … `c_10001_max`), `revenue_range`, `operating_status`, `ipo_status`, `founded_on`, `location_identifiers[]`, `funding_total` (money), `funding_stage`, `last_funding_type`, `last_funding_total`, `last_funding_at`, `num_funding_rounds`, `founder_identifiers[]`, `investor_identifiers[]`, `num_acquisitions`, `hub_tags` (`unicorn`…), `updated_at`.

**funding_round** (key fields): `uuid`, `identifier`, `investment_type` (Seed / Series A / …), `money_raised` (money), `announced_on`, `funded_organization_identifier`, `investor_identifiers[]`, `lead_investor_identifiers[]`, `num_investors`, `pre/post_money_valuation`, `is_equity`, `rank_funding_round`, `sentiment` (Positive/Neutral/Negative, from news).

**The momentum/signals stack (the directly relevant part — all in the paid Predictions & Insights package):**
- On the organization: `growth_score`, `growth_score_delta_d90`, `heat_score`, `heat_score_delta_d90`, `growth_insight_direction` (declining|stable|growing|uncertain), `growth_insight_confidence` (Low|Medium|High), `rank_org`, `rank_delta_d7/d30/d90`.
- Prediction entities: `growth_prediction`, `funding_prediction`, `ipo_prediction`, `acquisition_prediction`, `layoff_prediction`, `closure_prediction` — each with `probability_score` (0–1 double), `probability_tier` (`p100_positive_high` … `p500_negative_high` → "Very Likely"→"Very Unlikely"), `generated_on`, and feature flags (e.g. GrowthPrediction: `runway_speculation`, `key_leadership_hires`).
- Event entities: `layoff`, `key_employee_change`, `product_launch`, `partnership_announcement`, `press_reference`.

**Pro (web) vs API.** Different products with non-overlapping access — a Pro web subscription does **not** grant meaningful API access (most-missed point). Pro: $49–99/mo (web UI, no bulk export). API: custom/sales-gated, sold as packages — **Fundamentals** (firmographics), **Insights** (AI analyses), **Predictions** (the forecasts). Auth `X-cb-user-key`; base `https://api.crunchbase.com/v4`; **~200 calls/min**; cards return max 100 items.

**Limitations relevant to a momentum digest** (all high-confidence): (1) **data is periodic, not live** — real-time motion is Crunchbase's acknowledged weak spot; (2) **news is a separate thin layer** (`press_reference` + `sentiment` enum + AI summaries), not core firmographics, no article bodies; (3) **no single "trend score" primitive** — momentum is split across `heat_score`, `growth_score`, their deltas, `rank_delta_*`, and per-event `probability_tier`; (4) data is partly self-reported → imperfect for private cos; attribution ("Powered by Crunchbase") is contractually required.

**Implications for realistic mock data**
1. Identify everything by `uuid` + `permalink`; shape references as EntityIdentifier `{uuid, value, permalink, entity_def_id}` — nested objects, not FK ints.
2. Use **enum bands** for size/stage (`num_employees_enum`, `funding_stage`) — "c_01001_05000", not "1,200 employees".
3. Model momentum as **derived signals** (`growth_score`/`heat_score` + `_delta_d90`, `rank_delta_*`) and keep predictions as **separate objects** with `probability_score` + `probability_tier`.
4. Keep news/sentiment thin and separate (`sentiment` enum + `num_articles` + `press_reference` stubs).
5. Stamp `generated_on`/`updated_at` with realistic lag; gate the richest fields behind a notional "Predictions & Insights tier" so the mock honestly mirrors that these are paywalled, not free firmographics.

---

## 4. Python vs TypeScript — verdict and decision

**The "TS needs a wrapper" claim is FALSE.** Anthropic ships first-class SDKs in **both** Python and TypeScript (`anthropic-sdk-python` / `anthropic-sdk-typescript`); the **Claude Agent SDK is both**; the **MCP SDK lists TypeScript and Python both at Tier 1** (TS was authored first; 66M+ npm downloads). The kernel of truth: some *third-party* frameworks (LangChain, CrewAI) were Python-first — an ecosystem-breadth point about non-Anthropic tooling, not Anthropic's SDKs. ([anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python), [anthropic-sdk-typescript](https://github.com/anthropics/anthropic-sdk-typescript), [Agent SDK overview](https://platform.claude.com/docs/en/agent-sdk/overview), [MCP SDKs](https://modelcontextprotocol.io/docs/sdk))

**Crunchbase's stack:** polyglot, Rails-rooted (StackShare lists Ruby/Python/Java/Scala), frontend moving Ember/Angular → React/TypeScript; AWS + Algolia + SendGrid. **No clean "their team uses X."** The actual role ("Full Stack PM, Investor & Internal Platforms") emphasizes "vibe coding, spec-to-code workflows, rapid prototyping, integrating data, AI models, automation, APIs." Credible claim = *"I built it the way your internal-tools team builds: spec-first, AI-assisted, language as glue."* ([Crunchbase Engineering](https://about.crunchbase.com/topics/crunchbase-engineering/), [role posting](https://crunchbase.na.teamtailor.com/jobs/644322-full-stack-product-manager-investor-internal-platforms))

**Decision: Python.** The core value is explainable scoring (normalization, weighting, calibration) — data/stats work Python expresses most readably, and readability = defensibility in the eng deep-dive. It matches Sean's existing fleet (lower live-defense risk) and the Eval Harness (shared "trust engine" language), keeps continuity with the Ketaki session, and Pydantic gives a typed + runtime-validated Crunchbase schema. The "doesn't break" guarantee comes from the seam + tests + dedupe + fallback + the intent-audit gate — not the language's type system. TypeScript stays defensible (compile-time spec correctness, react-email, Vercel-cron); the call is reversible.

---

## Sources (primary)
Crunchbase: [Prediction Models & Performance](https://support.crunchbase.com/hc/en-us/articles/38557596732691-Crunchbase-s-Prediction-Models-and-Performance) · [Growth Score FAQ](https://support.crunchbase.com/hc/en-us/articles/46180336353043-Interpreting-Growth-Scores-FAQ) · [API Packages](https://data.crunchbase.com/docs/api-packages-overview) · [Org schema](https://data.crunchbase.com/reference/getorganization-3.md) · [Seed→A 2026 data](https://news.crunchbase.com/seed/data-bigger-deals-longer-seriesa-2026). Scoring: [Dawes 1979](https://www.cmu.edu) · [Rudin 2019](https://www.nature.com/articles/s42256-019-0048-x) · [OECD composite-indicator handbook](https://www.oecd.org/sdd/42495745.pdf) · [arxiv 2510.09465](https://arxiv.org/abs/2510.09465). SDKs: [MCP SDKs tier table](https://modelcontextprotocol.io/docs/sdk) · [Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview).
