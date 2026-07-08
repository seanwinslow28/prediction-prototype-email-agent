# Email Agent Explainer Video Design

## Context

The `vcbrief` take-home package already has three live Vercel prototype links:

- `https://vcbrief.vercel.app`
- `https://prediction-trust-card.vercel.app`
- `https://prediction-eval-harness.vercel.app`

The explainer video is a follow-up polish asset. It replaces a conventional demo walkthrough with
a memorable old-school animated explanation of the product and the PM thinking behind it. The
audience has already heard about the repo and build process during the interview, so this video
should not be a repo tour.

The source outline lives at `takehome-packaging/explainer-video-outline.md`. The one-pager and
`EXPLAIN.md` define the message: VCs do not need more raw data; they need a trustworthy signal
they can act on without re-verifying by hand.

## Goals

1. Create a 60-75 second sendable explainer video.
2. Make Sean's PM skills explicit through the story: problem discovery, problem selection,
   tradeoff discipline, scoped V1 execution, trust-first architecture, and production-minded
   guardrails.
3. Use a Rubberhose + Instructional Hybrid visual style.
4. Use a vintage instructional narrator and jaunty vintage training-film music bed.
5. Publish the video on a second static page at `https://vcbrief.vercel.app/explainer.html`.
6. Link to that page from the main `vcbrief` page with one pill labeled exactly
   `Email Agent Explainer Video`.

## Non-Goals

- Do not make a conventional click-through product demo.
- Do not turn the video into a GitHub or code walkthrough.
- Do not make the humor louder than the PM/product argument.
- Do not add GitHub links to the public package.
- Do not generate media until the script, scene plan, and prompts are approved.

## Site Integration

Add a second static page:

```text
site/explainer.html
```

The page should include:

- A concise title: `Email Agent Explainer Video`.
- A short intro explaining that this is a vintage-style explanation of the PM reasoning behind
  `vcbrief`.
- An embedded video player.
- A link back to `/`.
- Links to the Prediction Trust Card and Prediction Eval Harness.

Restore a single pill row on `site/index.html`, but only for the explainer:

```html
<a class="pill" href="explainer.html">Email Agent Explainer Video</a>
```

The hierarchy on the main page should be:

1. Email agent prototype explanation.
2. `Email Agent Explainer Video` pill.
3. Companion prototype links.
4. Embedded briefing.

The MP4 storage decision happens after final compression:

- If the final MP4 is small enough for easy static deployment, store it at
  `site/assets/vcbrief-explainer.mp4`.
- If the final MP4 is too large or slow to serve comfortably from the static site, store it on a
  hosted video/file service and embed that URL from `site/explainer.html`.

## Creative Direction

The visual lane is Rubberhose + Instructional Hybrid:

- Cheerful cartoon host.
- Bendy rubberhose limbs and expressive props.
- Labeled instructional diagrams.
- Safety-film framing around bad product choices.
- Post effects: film grain, dust, gate weave, slight flicker, light vignette, vintage audio color.

The video should feel clever and sendable after an interview. It should be funny because it treats
bad PM/product choices as workplace hazards, not because it becomes silly.

## Voice And Music

Voiceover:

- Vintage instructional narrator.
- Warm, slightly over-serious, and dry.
- The narrator refers to Sean as `our product manager`.
- The narrator should make PM judgment explicit without sounding like resume copy.

Music:

- Jaunty vintage training-film bed.
- Light pizzicato, woodwinds, brushed percussion, or small brass.
- Low enough to sit under narration.
- No vocals.

## Story Arc

Core structure:

```text
VC has a problem -> PM finds the real problem -> PM chooses the right slice ->
VCBrief solves it -> partner gets tomorrow's news in today's inbox.
```

The problem is not lack of data. The problem is that existing signals force the VC partner to
re-verify black-box outputs by hand. The solution is a scoped email agent that turns Crunchbase-
shaped signals into a ranked, explainable, guarded morning briefing.

## Scene Plan

### Scene 1: The Problem

Visual: A VC partner is buried under raw updates, alerts, black-box scores, and newsletter stacks.

Narrator purpose: Establish that more data has not made the partner more helped.

PM skill: User problem framing.

On-screen label: `Problem: signal disguised as homework`.

### Scene 2: The PM Diagnosis

Visual: `Our product manager` stops a dashboard conveyor belt and points to a sign:
`What must the partner trust?`.

Narrator purpose: Show that the PM does not start by building another dashboard.

PM skill: Discovery and problem selection.

On-screen label: `Ask the right question first`.

### Scene 3: The Scope Cut

Visual: Three tempting but deferred machines appear: `CRM Maze`, `Live API Ceremony`, and
`Unvalidated Model`. The PM pulls a big lever labeled `V1`.

Narrator purpose: Show what was deliberately cut and why.

PM skill: Tradeoff discipline and half-day scoping.

On-screen label: `Cut what does not prove the thesis`.

### Scene 4: The Solution Machine

Visual: The `VCBrief-O-Matic` accepts watchlist signals and outputs ranked movement, action chips,
evidence, and trust reads.

Narrator purpose: Explain the product mechanism.

PM skill: Turning the problem into a coherent workflow.

On-screen label: `Evidence in. Briefing out.`

### Scene 5: The Guardrails

Visual: A safety poster shows three rules: `Rubric counts`, `LLM narrates`, `Three gates to send`.

Narrator purpose: Explain why the agent is trustworthy enough to email people.

PM skill: Production-minded agent design.

On-screen label: `Do not let the LLM count`.

### Scene 6: The Trust Layer

Visual: Two sibling machines feed confidence into the briefing: `Prediction Trust Card` and
`Prediction Eval Harness`.

Narrator purpose: Connect the companion prototypes to the email agent.

PM skill: Systems thinking across product surfaces.

On-screen label: `Trust is a product layer`.

### Scene 7: Tomorrow's News

Visual: The VC partner opens the final condensed morning email. The hero card reads
`Micro-Industries ↗`. The card suggests a market-forming signal based on Crunchbase's
Micro-Industries concept. The partner reads it, understands the signal, smiles, and gives a
thumbs up.

Narrator purpose: End on the benefit.

PM skill: Delivering a simple decision moment from complex data.

On-screen label: `Micro-Industries ↗`.

Closing line:

```text
He's got tomorrow's news... in today's inbox.
```

## Micro-Industries Reference

The final scene may reference Crunchbase Micro-Industries because it connects directly to
Crunchbase's current data direction. Crunchbase's Knowledge Center describes Micro-Industries as
granular market groupings that organize companies and products into precise segments that evolve
with private-market changes. It says they help identify emerging market categories earlier and,
as of June 2026, cover 5.1K+ micro-industries, 2.7M organizations, and 13.2M products.

Source:
`https://support.crunchbase.com/hc/en-us/articles/52084750674707-What-are-Micro-Industries`

Use this reference as context for the final email card. Do not over-explain it in the video.

## Script Requirements

The script is the source of truth for all generated media.

Format each scene with:

- Scene number and title.
- Visual beat.
- Voiceover line.
- On-screen label.
- PM skill demonstrated.
- Image prompt notes.
- Motion prompt notes.

Target voiceover length:

- 130-160 words total.
- 7 scenes.
- 60-75 seconds.

Tone:

- Dry and clever.
- Clear enough for a product executive.
- No inside jokes that require knowing the repo.
- No claims that the prototype literally predicts the future.

## Generation Workflow

1. Write and approve the final script.
2. Write one GPT Image 2 prompt per scene.
3. Estimate GPT Image 2 cost before generating.
4. Generate one 16:9 keyframe per scene with `gpt_image_2`.
5. Review keyframes and regenerate weak ones before motion.
6. Write one Seedance 2.0 motion prompt per accepted keyframe.
7. Estimate Seedance 2.0 cost before generating.
8. Animate each keyframe into an approximately 9-second clip with `seedance_2_0`.
9. Generate vintage narrator voiceover.
10. Generate or select the jaunty vintage training-film music bed.
11. Assemble clips, VO, music, captions, and vintage post effects locally.
12. Compress/export final MP4.
13. Add `site/explainer.html` and the main-page pill.
14. Deploy `vcbrief.vercel.app` and verify `/explainer.html`.

## Higgsfield Model Defaults

Image:

```text
model: gpt_image_2
aspect_ratio: 16:9
quality: medium
resolution: 1k
batch_size: 1
```

Motion:

```text
model: seedance_2_0
aspect_ratio: 16:9
duration: 9
resolution: 720p
genre: comedy
generate_audio: false
mode: std
```

Voiceover:

```text
model: text2speech_v2
provider: seed_speech
voice_id: dc382508-c8bd-443c-8cb2-46e57b8d2e6f
voice_name: Sterling
voice_type: preset
```

Sterling is the first candidate because the narrator should read as male, warm, and over-serious.
If Sterling does not produce the right period tone, test `Arthur` or `Harrison` before switching
providers.

Music:

```text
model: sonilo_music
duration: 75
prompt: jaunty 1950s corporate training film instrumental bed, pizzicato strings, light woodwinds, brushed percussion, small brass stabs, warm mono vintage texture, upbeat but unobtrusive, no vocals
```

If Sonilo output is weak, use `seed_audio` for a second pass with the same musical brief and
document the change in the implementation plan before final assembly.

## Verification

Before publishing:

- Confirm the final video plays locally.
- Confirm voiceover is intelligible over music.
- Confirm the closing line is exactly: `He's got tomorrow's news... in today's inbox.`
- Confirm `site/explainer.html` loads locally.
- Confirm the main page pill is labeled exactly `Email Agent Explainer Video`.
- Confirm `/explainer.html` works after Vercel deployment.
- Confirm the video does not reintroduce GitHub/repo-tour framing.

## Implementation Decisions Deferred Until Assets Exist

These decisions depend on the actual generated media and must be resolved in the implementation
plan before publishing:

- Whether the final MP4 is stored in `site/assets/` or embedded from a hosted URL.
- Final compression target after the generated clips exist.
- Whether the generated narrator and music pass quality review or need one alternate generation
  attempt.
