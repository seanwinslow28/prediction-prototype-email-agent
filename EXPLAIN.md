# EXPLAIN: how I got here

The README tells you how vcbrief works. This doc is the part I actually care about: how I decided
what to build, what I said no to, and what I'd ask a real user before writing another line of code.

## The problem I picked, and why

VCs are drowning in data and starved for signal. Crunchbase already puts a growth score and a heat
score on every company, and so does everyone else in the category. What nobody ships is the *why*:
the score sits next to a trend arrow and one teased contributing factor, and the partner is left to
either trust a black box or go re-verify the flag by hand. A signal you have to re-verify isn't a
signal. It's homework.

So the product is not "another score." It's the missing half of the score that already exists: a
briefing where every number decomposes into the evidence that produced it, delivered where a partner
actually starts their morning, in their inbox.

## How I found the problem (the honest version)

In a real engagement I'd start with partner interviews, and the first question would be: *"When you
get a momentum flag today, do you act on it, or do you verify it first?"* That one answer decides
whether the product's hero is the explanation or the calibration.

I couldn't interview Crunchbase's customers for a take-home. So I did the next-honest thing: I ran
Fusion Discovery Council, a research tool I built that mines real, fetched user complaints from the
web and drops any claim it can't trace to a source URL. Five runs, 32 verified pain points.

What it told me was inconvenient, which is how I knew it was working. The loudest, most-corroborated
pains are mundane: stale data, no contact layer, brittle CRM workflow. Those are expensive
data-acquisition and distribution bets, not prototype material. The trust cluster (predictions that
look precise but perform near chance, black-box scores that stall adoption) was lower-frequency but
highest-severity, and it's the one gap only Crunchbase's labeled history can serve. I chose it on
severity and defensibility, not frequency, and I'd defend that call the same way to a real roadmap
review.

Then, mid-build, I ran a second discovery round on the delivery layer itself: what do investors
actually complain about in daily briefing emails? Four independent methods (another council run,
Perplexity, ChatGPT, and a manual web pass), and they converged on five themes: empty-calorie
emails, event floods with no prioritization, signals with no "so what," no relevance to the firm's
own portfolio or thesis, and the synthesis burden dumped on the reader. Most of that validated
what was already built: the action chips are the "so what," the watchlist scoping is the relevance,
the dedupe answers the duplication fatigue. What it changed was the top of the email (more below),
the subject line, and the V2 ordering. One evidence-quality note, because it matters: my own tool
flagged provenance problems in some of its citations, and there's little direct "I hate my digest"
commentary from VCs on the public web. Most of the evidence is inferred from praise of good digests.
I treated it as directional, and leaned hardest on the one first-person source that exists: what VCs
themselves demand from founder update emails. TL;DR first, one takeaway that stands out, metrics up
front. Knowing how strong your evidence is happens to be the whole thesis of this prototype.

## The decisions, and what they cost

**The rubric owns every number; the LLM only narrates.** Momentum is a transparent weighted sum over
standardized leading indicators (funding recency, round size, headcount growth, competitor density).
The literature backs this for high-stakes scoring (Dawes 1979, Rudin 2019), but the practical reason
is simpler: a score an investor might act on has to be reproducible and auditable, and LLM-generated
scores are neither. The cost: a v0 rubric is less sexy than a learned model, and its weights aren't
validated yet. It says so, on screen, and the validation path (backtest against "raised next round
within 12 months") is documented.

**A fabrication validator enforces the boundary.** The LLM writes prose from computed facts only.
Every numeric token in the prose gets checked against the fact set; one invented figure and the whole
narration is discarded for a deterministic template. The email always renders. Cost: the fallback
prose is plainer. Worth it: the agent literally cannot hallucinate a number into a partner's inbox.

**Mock data behind a real seam.** Everything reads through one `DataSource` interface. The mock
serves Crunchbase-shaped fixtures today; the real client is a documented stub carrying every
integration concern (rate limits, pagination, auth, freshness) so the swap is one class. I chose
zero live-API risk for the demo and spent the honesty budget writing down exactly what the real
integration costs.

**A three-gate send guard.** This is an agent with data access that emails real people, so I treated
it like production. A real send requires an explicit flag, real SMTP credentials, and a non-empty
recipient list. Missing any one, it refuses cleanly and renders the preview instead.

**The lede got redesigned after I read it as a user.** The first render opened with a faithful,
complete restatement of every mover: a wall of words above four well-designed cards saying the same
thing. Right data, wrong contract. A partner triages email in layers: five seconds (do I care
today?), sixty seconds (what's my move?), five minutes (why should I believe it?). So the narrative
contract changed from restatement to synthesis: three glance chips, a three-sentence lede with zero
numerals in it (which as a bonus makes it fabrication-proof by construction), the one exception
bolded, and a subject line that carries the count and the exception instead of a generic label. The
cards keep owning the numbers. The discovery round sharpened this: the evidence says investors want
fewer words AND more context, which sounds like a contradiction until you treat it as an
information-architecture problem. The lede gets shorter; the decomposition underneath gets to stay.
Layering resolves the tension outright.

## What I deliberately did not build

One honest timing note: the spec package in docs/ predates this assignment. It came out of my panel
prep, because I'd already decided this was the prototype worth building. The take-home's half day
went into executing that plan into a working V1, the delivery-layer discovery round, and the
packaging you're reading. I'd rather you know the real math than be quietly impressed by fake math.

The half-day cap is part of the assignment, so I spent it where the product argument lives and cut
everything else on purpose: no scheduler (the snapshot diff makes cadence a config decision, not an
architecture decision), no chat mode (the core functions are designed as tools for later), no
per-recipient personalization (a config seam exists), no learned scoring model (same interface,
swap when there's held-out validation data), no live Crunchbase API (documented stub). Each of these
is a seam in the code, not a missing thought.

## The questions a partner would throw at this

These are the edge cases I pressure-tested the design against. Some have shipped answers, some have
designed seams, and one has a stance I'd want to defend out loud.

**"Can I add more companies? What happens at 200?"** The watchlist is config, so adding is trivial.
The interesting question is scale: at 200 companies the digest must not become 200 cards. The design
answer is that the digest never grows; the bar rises. A momentum threshold gates entry, sections are
ranked and capped, and everything below the fold goes to the sourcing and market sections. Past
that, per-partner filters (the fintech partner sees fintech) are the P1 seam.

**"Can I control what leads the email each morning?"** Today: deterministic, score-sorted, and the
glance strip calls out the exception that needs attention. A partner who wants sector-first or
stage-first ordering is asking a preference question, and preference questions belong in recipient
config. What I would not do is rotate companies for variety. This briefing is exception-based by
design: you appear in it because something changed, not because it's your turn.

**"How do you decide what makes the digest at all?"** Three filters, in order: is it new (the
snapshot diff kills anything already reported), is it material (above threshold), is it ranked
(highest momentum first, capped per section). The most important call: an empty briefing is a valid
briefing. "No notable movement this cycle" is one sentence, and it's the cheapest trust I can buy.
The moment a digest manufactures signal to justify its own existence, a partner stops reading it.

**"What if I disagree with a score?"** That's the point of decomposition: you argue with a factor,
not a vibe. "Headcount +18% is stale, they had layoffs Friday" is a productive disagreement that
improves the data. The V2 answer is a feedback loop: thumbs per signal, measured against the ≥70%
useful-flag target in the PRD, feeding rubric revision.

**"What if the data is stale or missing?"** The trust chip degrades honestly. A mover whose momentum
leans on one aging event wears "Verify" instead of "Reliable," with the reason spelled out. In
production that chip is fed by the eval-harness hit-rate (the companion prototypes linked from the
briefing page show that layer working).

**"Two of my portfolio companies compete with each other."** Derivation is deterministic:
competitors are computed from shared categories, and portfolio companies are excluded from each
other's competitive-watch entries. They can both appear as movers; they can't be flagged as threats
to each other in the same breath.

**"Can it go to Slack instead?"** Delivery is an adapter behind the email sender. Slack is a new
adapter, not a rewrite. Same for daily versus weekly: the snapshot diff makes the briefing
cadence-agnostic, so frequency is one config value.

**"Why would I read this instead of my ten newsletters?"** Because it isn't news. Investors report
the same funding round arriving in eight different newsletters and 90-plus minutes a day of reading
to find what matters. This briefing only contains what changed on your watchlist and in your
markets, deduped against everything it has ever told you, ranked, capped, and scannable in under
five minutes. It won't replace your newsletters. It just means you can skim them without worrying
you missed something on your own portfolio.

**"What stops it from spamming us?"** The dedupe guarantee: a signal appears in exactly one
briefing, ever, and there's a test that proves it. Plus the send guard above.

**"What about a malicious company description?"** Prompt injection through third-party data is in
the security audit: the LLM prompt explicitly marks company and news text as untrusted data, and the
fabrication validator bounds the damage a hijacked narration could do. Secrets live in env vars,
never in the repo, never in logs.

## What V2 looks like, in order

1. **The feedback loop.** Thumbs per signal. It's the cheapest instrument that turns "I think this
   is useful" into a measured number, and it's what makes every later decision (weights, thresholds,
   personalization) evidence-based instead of taste-based.
2. **Calibration confidence per signal.** Wire the eval-harness hit-rates into the trust chips, so
   "Reliable" means "this class of call is right 79% of the time," not "the inputs looked complete."
3. **Per-recipient filters.** The config seam exists, and the research is blunt about it: generic
   briefings get ignored. This is the first personalization dollar.
4. **Outlier-vs-trend labeling.** In a market where a handful of AI mega-rounds distort every
   aggregate, a good briefing labels a signal as market-wide trend or outlier. The rubric's
   percentile normalization is the natural seam for it.
5. **The real `CrunchbaseSource`.** One class, documented, behind the existing seam.
6. **A learned model, maybe.** Only behind the same scoring interface, only when there's held-out
   outcome data to validate against, and only if it beats the boring rubric it replaces.

## The toolchain, because the process is the point

I mentioned in our conversations that I run my work through agentic skills, some found in the
open-source community and some I built. This project is what that looks like in practice, so
here's the honest inventory:

- **Brainstorming and planning** came from the superpowers skill library (open source, GitHub:
  obra/superpowers): a brainstorming discipline that forces scope questions before any code, and a
  subagent-driven, test-first execution loop. Nothing here was vibe-coded; every task started with
  a failing test.
- **The audit gate is mine.** The intent spec ran through my published intent-engineering MCP
  server, which scores a spec 1 to 25 against acceptance criteria and failed this one twice before
  it passed. Those two failures are documented in the repo (docs/02b) because they were the most
  useful hour of the project.
- **Discovery is mine too.** Fusion Discovery Council, the pain-point miner described above, plus
  cross-checks through Perplexity and ChatGPT. Different vendors have different blind spots;
  convergence across them is the signal.
- **PM skills for the unglamorous parts:** a red-team pass on the PRD before it hardened, and a
  pre-mortem on this package before sending it.

None of this is tooling for its own sake. The through-line of my interviews was that a PM's
leverage now comes from building the machine that does the work. This take-home was produced by
that machine, supervised the whole way.

## The process, briefly

Research brief, PRD, a red-team pass on the PRD, then an intent spec run through an audit gate (my
own intent-engineering MCP server) that failed it twice before passing 25/25. The failures were the
useful part: one hard constraint was living in a prompt instead of the architecture, and unattended
ambiguity had no defined behavior. Then a test-first build against that spec: 83 tests, fully
offline, LLM and SMTP injected and mocked. The full trail is in `docs/00` through `docs/07`.

That's the actual thesis of this take-home: an agent that emails investors is production software
wearing a demo costume, and the way you keep it honest is to decide what it must never do before
you teach it what to do.
