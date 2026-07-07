# vcbrief: what I built, the decisions, and why

*A VC intelligence briefing agent. Synthetic data, spec-first, built to be defensible. The short version of how I got here and why.*

## The problem, and who has it

Start with the partner, not the software. A VC's real job isn't reading a dashboard. It's staying ahead of a consequential move, a portfolio company raising, a new competitor, momentum shifting, so they can act early and then defend that call to their investment committee. Today they either drown in raw Crunchbase data or skip monitoring and find out late, and either way they don't trust the opaque "heat" scores the category ships, so they re-verify every flag by hand. The job to be done is "keep me ahead of my portfolio and my markets, and give me something I can defend." Nothing on the market does that last part well.

So I built an agent that watches the fund's portfolio, competitors, and markets and emails a short briefing led by an explainable momentum score. Not a data dump. "This company is heating up, here's the decomposed why, and here's how much to trust it."

## The decisions, and the tradeoffs

**Why an agent, not a dashboard.** Monitoring a moving target is work you hand to something that runs on a schedule and only interrupts you when something changed. A dashboard makes the partner go look. An agent comes to them, and stays quiet when there's nothing to say.

**Why email.** It's where a partner already lives, it's asynchronous, and it's an artifact they can forward straight into an IC discussion. No new tool, no login, no training. The briefing is the interface.

**Why a mockable Crunchbase client.** I didn't want the product waiting on API access, or the data boundary left vague. Everything reads through a read-only DataSource interface with a synthetic 12-company fixture behind it; the real v4 client is a one-class swap, with the rate-limit, pagination, and auth concerns already written down. So I built and tested the whole product with no key, and the seam is read-only by construction, because there are no write methods to misuse.

**Why spec-first and tested.** This is the part I care about most. I wrote an intent spec before any code, it cleared a 25/25 audit, then built test-first: 54 tests, fully offline. Underneath all of it, the rubric owns every number and the model only narrates, with a validator that throws out any figure the prose invents. A confident briefing that's quietly wrong is the one thing a trust product can't ship, so I made it structurally impossible instead of hoping for it. Same reason a real send needs an explicit flag, credentials, and a recipient list, or it refuses cleanly. The guardrails aren't decoration. They're the product.

**What I cut, on purpose.** One fund, one rubric, a guarded send, synthetic data. I left out live API wiring, per-fund thesis config, a feedback loop, and chat. Not because they don't matter, but because the assignment was half a day and the job was to prove the spine: explainable momentum, a calibration read, zero fabrication, no duplicate noise. A smaller thing that holds beats a bigger thing that's half-wired. That's the product's own principle, trust over coverage, turned on its own build.

## What I'd do next

You asked what I'd add. The honest answer is the V1 stops one step short: it tells you a company is hot, not what to do about it. So after we talked I built the upgrade I'd prioritize, an Action + Calibration layer. Every flag now carries a recommended move, double down, intervene, or source, and a read on how much to trust it. My favorite case is a portfolio company wearing a high heat score whose headcount is quietly contracting: the agent says intervene and verify, not double down. That's "calibrate, don't suppress" running inside the product, not described in a deck.

One honesty note, because it's the point: on synthetic data that trust read is evidence quality, completeness, freshness, contradiction. In production it's the per-segment hit-rate from an eval harness. The label is the seam; the number behind it is a real system's job.

After that, in priority order: competitor-threat signals that fire when a rival raises, per-fund thesis fit that ranks by the fund's real criteria, a usefulness feedback loop that points the eval idea back at the agent, source drill-down for IC defense, and a chat mode over the same read-only core. I'd sequence them by what a partner feels first, not by what's easiest.

## The other two, same thread (bonus)

Before this panel I'd built two other pieces on the same idea. The Prediction Trust Card makes one Crunchbase prediction defensible to an investor by leading with a per-company hit-rate instead of a bare confidence score. Its internal twin, the Eval Harness, computes and human-validates that hit-rate before it's allowed in front of anyone. Together the three are one system: the harness computes the truth, the card shows it to an investor, the agent acts on it. Data to prescription to execution, with explainability as the product. Sharing those in case they're useful. The briefing agent is the one you asked for.
