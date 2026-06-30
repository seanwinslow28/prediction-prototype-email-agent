# PRD Red-Team — VC Intelligence Briefing Agent

Attacked the steelman of each load-bearing claim (not strawmen), ranked by impact × likelihood × cheapness-to-test, weighted toward what's checkable this week before the panel. Mitigations are folded into [`01-prd.md`](./01-prd.md) §3.1 + requirements #2/#4.

## Top kill-assumptions (ranked)

**1. Explainability is the unfilled gap, and the buyer actually wants it.** The whole positioning rests on it.
- *Fails if:* busy GPs want more *accurate/complete* flags and will take an accurate black box; OR Crunchbase already ships full factor attribution in an Enterprise tier (their UI teases "Top Contributing Factors" — same idea, thinner).
- *Evidence this week:* re-read the five `crunchbase-discovery/` ledgers for trust-vs-coverage; skim Enterprise/Predictions tier docs for existing attribution.
- *Kill criterion:* if attribution already ships, or ledgers say users want volume over transparency → reposition to **calibration** (confidence read — rarer) or noise reduction.
- *Cheapest test:* in the room — *"When you get a momentum flag, do you act on it or verify it first?"* Validates or kills the thesis live, and models discovery.

**2. This one prototype wins all three panels.** Product / eng / xfn grade differently.
- *Fails if:* the product round grades discovery/prioritization and a polished build crowds out that story (the "creative who can't PM" trap); OR the eng round expects live building and a canned skeleton reads as brought-a-demo.
- *Evidence this week:* map each interview to what it evaluates; rehearse one **live extension** on the skeleton (add a signal to the rubric live) for the eng round.
- *Kill criterion:* if a round tests something the artifact doesn't show → prep a separate story for it.
- *Cheapest test:* a 20-min dry run presenting the same artifact three ways; note where it strains.

**3. A transparent rubric over mock data feels credible, not circular.** On invented data you choose the inputs that make the output.
- *Fails if:* the mock is hand-tuned to flatter the rubric → "you're explaining scores you reverse-engineered," and reproducible just means transparently arbitrary.
- *Evidence this week:* seed from **real public funding facts**; gut-check the output ranking against what you know is hot.
- *Kill criterion:* if the ranking feels author-driven → re-pick factors/signs; add a visible "here's how I'd validate against real next-round outcomes (AUROC)."
- *Cheapest test:* run the seeded rubric once; sanity-check 5 rankings. Five minutes.

**4. "Mock behind a seam" reads as rigor, not dodging the hard part.** For the eng deep-dive.
- *Fails if:* the engineer reads mock as "avoided the real integration" — and the interesting engineering (rate limits, pagination, messy records, Pro-vs-API access) is what the mock hides.
- *Mitigation:* write the `CrunchbaseSource` stub with the real concerns documented in code (200/min, 100-item card pagination, retry/backoff, `X-cb-user-key`, periodic-not-live).
- *Talking point:* "The mock isn't avoidance — here's the real client's interface and every messiness I'd handle; swapping it is one class."

**5. The live email send is worth including.** Low stakes, live-failure surface.
- *Fails if:* SMTP/app-password/deliverability flakes in the room and undercuts the "doesn't break" thesis.
- *Kill criterion / test:* test 3× before the interview; if not rock-solid → demo the preview + a screenshot of the real send. Gate the demo on the preview; the send is a bonus, never the spine.

## What's well-reasoned (not manufactured doubt)
- The deterministic-rubric / LLM-narrates-only split is correct and research-backed (Dawes, Rudin).
- "LLM never authors a number" neutralizes the "AI hallucinates data" objection by construction.
- The non-goals discipline (defer chat, scheduling, routing, real client) is right for a skeleton and protects the demo.
- The Trust Card + Eval Harness "trust engine" tie-in is coherent, not a stretch.

## What I couldn't assess
- Actual user demand (explainability vs coverage) — needs a real GP's voice; the discovery ledgers are the closest proxy.
- Each interviewer's real grading rubric — inferred from the role.
- Live-send deliverability from Sean's specific Gmail — only the pre-interview test settles it.

## Highest-leverage move
Kill-assumption #1's cheapest test: walk in ready to *ask* whether they act on flags or verify them, rather than assert the gap. De-risks the thesis and models the discovery instinct the product round wants.
