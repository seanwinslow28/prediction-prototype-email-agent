# Intent-Spec Audit Trail — the acceptance gate before any code

This is the gate the whole pitch rests on: **the agent's intent spec must clear an acceptance gate before a coding agent is allowed to build it.** The gate is my published `intent-engineering` MCP server's `audit_intent_spec` tool — it scores a spec against a **25-item validation checklist** and **5 fatal anti-patterns** (drawn from the intent-engineering skill: the Klarna intent-gap, prompt-based hard constraints, activity-vs-outcome confusion, vibe-coded edge cases, missing stop rules).

Spec under audit: [`02-intent-spec.md`](./02-intent-spec.md).

## The runs (the gate did real work)

| Run | Score | Anti-patterns | What the gate caught |
|---|---|---|---|
| 1 | **1/25** | vibe-coded-edge-cases, missing-stop-rules | The spec was authored as raw YAML; the auditor's parser only recognizes `---`-delimited frontmatter or real markdown headings, so every section read as *missing*. A spec the tooling can't parse is a spec that can't be enforced. |
| 2 | **24/25** | none | Reformatted to a markdown spec with proper headings; one steering line ("never introduce a number…") was rewritten so its harm-verb wasn't mistaken for an *unenforced* hard constraint. The lone remaining warn: a scheduled agent with no **Zero-Interaction Mandate**. |
| 3 | **25/25** | none | Added the Zero-Interaction Mandate: when run unattended the agent never blocks for human input mid-run — it renders the preview and defers the send to an explicit, async `--send`. |

## Why this matters (the interview point)

The gate did not rubber-stamp the spec — it **failed it twice and forced two real improvements** before any build code exists:

1. **Enforceability** — it refused a spec its own tooling couldn't parse. An intent spec that can't be machine-read can't gate a coding agent.
2. **Constraint placement** — it flagged a "never…" sitting in the *steering* (prompt) layer without an architectural enforcement, the exact "prompt-based hard constraints" anti-pattern that makes agents break under adversarial input. The fix moved the teeth into architecture (`EmailSender` guards, a post-generation fabrication validator, read-only `DataSource`).
3. **Unattended safety** — it forced an explicit answer to "what does this agent do when it's running alone at 6am and hits an ambiguous decision?" — defer to a safe default and log, never block.

This is the difference between *vibe-coding* an agent and *engineering* one: the spec is an artifact with an acceptance test, and the acceptance test gates the build. The final 25/25 spec is the contract the implementation plan and the tests are written against.

## Final result

```
validation_score: 25/25
anti_patterns_detected: []   (all 5 clear)
sections: objective, user_goal, desired_outcomes, health_metrics,
          strategic_context, constraints, decision_authority,
          edge_cases, stop_rules_verification  — all PASS
```
