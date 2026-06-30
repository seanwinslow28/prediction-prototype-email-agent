# 5-minute demo script — VC Intelligence Briefing Agent

For the panel's product round (the deep-dive into the prototype you started with Ketaki). Beats, not a teleprompter — say it in your own voice. The non-negotiables: lead with the *problem and the gap*, let the **decomposed momentum card** be the hero, and protect the "doesn't break" thesis (gate the demo on the preview, never a flaky live send).

## Pre-flight (have these open, in this order)
1. `out/digest_preview.html` rendered in a browser tab (the hero artifact).
2. `docs/02b-intent-audit.md` (the `1/25 → 25/25` trail).
3. A terminal at the repo root (`pytest -q` ready to run; `python -m vcbrief.cli --config config.example.toml` ready).
4. *(Optional)* a screenshot of a successful real send to your Gmail — your safety net for beat 4.
5. Crunchbase Pro on a company profile (e.g. NinjaOne) in a tab — to show the gap you're filling.

## The arc

**0:00–0:30 — The problem and the gap (hook).**
> "VCs are drowning in data and starved for signal. Crunchbase already gives every company a growth score and a heat score —" *(flash the NinjaOne profile)* "— but look: it's a number and a trend arrow, and the 'why' is one teased factor, half of it paywalled. Every tool in this market does the same thing: a black-box score wrapped in a named-signal feed. So I built the piece that's missing — the *why*."

**0:30–1:45 — The hero: the explainable digest.**
Show `digest_preview.html`. Point at one momentum mover.
> "This is the weekly briefing the agent emails the partner and their team. It leads with momentum — but every score is decomposed: this company is at 78 *because* it closed a $40M round nine days ago, headcount is up 18%, and two new competitors just entered its category — each with its point contribution. That factor-level attribution is the thing no incumbent ships. And it's honest about confidence."
Land the soundbite:
> "The key design choice: the LLM writes the story, but a plain-Python rubric owns the number. So the score is reproducible, auditable, and literally can't be hallucinated."

**1:45–3:00 — Why it doesn't break (the engineering credibility).**
> "The reason I can put this in front of an investor is that I planned it before I built it." Open `02b-intent-audit.md`.
> "I wrote the agent's behavior as an intent spec and ran it through an acceptance gate — my own published MCP server. It failed twice before it passed: it caught a hard constraint I'd left in the prompt instead of in the architecture, and it forced me to define what the agent does unattended on an ambiguous call. One to twenty-five, to twenty-five out of twenty-five."
Then, quickly, the teeth:
> "So the LLM never authors a number — a validator rejects any figure that isn't in the computed facts. It dedupes, so it never emails the same signal twice. And it physically can't send mail without an explicit flag, real credentials, and a recipient list." *(If time: run `pytest -q` — green — "every one of those is a test.")*

**3:00–4:00 — Make it collaborative (this is a build-together round).**
Don't just present — hand Ketaki the wheel.
> "Here's where I'd love your read. Two ways I could take this —" and offer a real fork: *(a)* personalize the digest per partner (the fintech partner only sees fintech momentum), or *(b)* add a calibration layer that flags 'directionally reliable vs overconfident' per signal using Crunchbase's published model accuracy. "Which feels more valuable to an investor?" Then build a slice of whatever she picks live (e.g., add a new factor to the rubric, or a per-recipient filter) — narrating as you go.

**4:00–4:45 — Tie to strategy + run the discovery move.**
> "This is the investor-facing embodiment of 'data to prescription to execution' with explainability as the product — and it's the third piece of a trust-engine thread I've been building." Then the discovery question (this de-risks the whole thesis and models the instinct):
> "Genuinely curious — when one of your investors gets a momentum flag today, do they act on it, or do they go verify it first? Because that answer is what decides whether the hero here is the explanation or the calibration."

**4:45–5:00 — Close.**
> "The point I care about most: this is an agent with API access that sends email to real people — so I treated it like production. Spec, audit gate, guardrails, tests. That's how I'd ship internal AI tools here." Stop. Let them drive Q&A.

## If something breaks (protect the thesis)
- **Never** fire the live send if it was at all flaky in testing — show the preview and the screenshot instead. A failed live demo undercuts the exact claim you're making.
- If the CLI errors, fall back to the already-rendered `digest_preview.html` in the browser; the artifact stands on its own.
- If asked something you didn't build: say "deferred, here's the seam" and show the stub. The non-goals are a feature.

## Anticipated questions (crisp answers)
- **"Python or TypeScript — why?"** → "Both are first-class for Anthropic's SDKs; neither needs a wrapper — the MCP SDK is actually TypeScript-first. I chose Python because the core is explainable scoring — normalization, weighting, calibration — which is data work Python expresses most readably, and it matches the harness that computes my trust metrics. If your team standardized on TypeScript I'd port it."
- **"How do you know the weights are right?"** → "I don't yet — that's why it's equal-weight and labelled v0. Dawes shows equal weights on standardized inputs beat tuned weights until you have held-out data. The next step is a backtest against 'raised next round within 12 months,' AUROC around 0.82 is achievable."
- **"It's mock data — did you handle the real API?"** → "The mock is behind a seam, and the real client is a documented stub — rate limits, pagination, auth, the Pro-vs-API access gotcha are all written down. Swapping it in is one class, no upstream changes."
- **"What stops it hallucinating a funding number?"** → "The LLM never touches a number — the rubric computes them, and a validator rejects any figure in the prose that isn't in the computed facts, falling back to a deterministic template."
- **"Isn't this just Crunchbase's growth score?"** → "Crunchbase has the score; what it doesn't ship is the decomposition and a calibration read. That's the whole product — the defensible 'why,' which is exactly the explainability your CPO calls a feature."

## Per-round adaptation
- **Product (60m):** this script. Weight beats 1, 2, and 3 (collaborate).
- **Eng deep-dive (45m):** open with beat 3; walk the seam, the fabrication validator, the test suite; offer to extend the rubric live. Have `03-implementation-plan.md` open.
- **Cross-functional (45m):** weight beat 1 (the user problem), the discovery question, and how you'd partner with data-science on validating the rubric and with the platform team on the real client.
