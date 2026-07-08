# Take-home Vercel Package Design

## Context

The take-home package should now lead with the deployed email agent prototype and treat the
Prediction Trust Card and Prediction Eval Harness as companion prototypes. Sean was told to send
Vercel links rather than the GitHub repo or a walkthrough video, so the public package should stop
surfacing those two links.

The repo currently has:

- `site/index.html`, a static wrapper around `site/briefing.html`.
- `takehome-packaging/note-onepager.md`, the source for the attached one-page PDF.
- `takehome-packaging/joey-message.md`, the draft email.
- `takehome-packaging/deploy-plan.md`, the local send checklist.

`takehome-packaging/` is gitignored, so those files are local send artifacts rather than public
repo deliverables.

## Goals

1. Ship three clean Vercel links:
   - `vcbrief.vercel.app`
   - `prediction-trust-card.vercel.app`
   - `prediction-eval-harness.vercel.app`
2. Remove GitHub repo and three-minute walkthrough links from the public wrapper and send package.
3. Keep the email agent prototype as the hero artifact.
4. Include the spruced-up one-pager as an attached PDF.
5. Defer the funny explainer video until after the three prototype links are live.

## Non-Goals

- Do not build a new marketing hub before send.
- Do not require a walkthrough or explainer video for the first send.
- Do not expose the repo link unless the recipient asks for implementation details.
- Do not commit `takehome-packaging/` artifacts unless the ignore policy changes intentionally.
- Do not generate GPT Image 2 or Seedance 2.0 media during this package-deploy pass.

## Delivery Architecture

The public package has three Vercel URLs.

### `vcbrief.vercel.app`

The primary link. It should deploy the static `site/` folder and show:

- The `vcbrief` wrapper page from `site/index.html`.
- The generated briefing inside the same-origin `site/briefing.html` iframe.
- Companion links to the Prediction Trust Card and Prediction Eval Harness.

It should not show GitHub or walkthrough pills.

### `prediction-trust-card.vercel.app`

The first companion prototype. It makes one prediction defensible by explaining why a prediction
should or should not be trusted.

### `prediction-eval-harness.vercel.app`

The second companion prototype. It demonstrates the evaluation layer that keeps prediction quality
honest.

If any preferred alias is unavailable, choose the closest professional fallback and update every
source that references the URL.

## Page Content

Update `site/index.html` to remove the `.links` pill row entirely. The page should flow directly
from:

1. Brand.
2. Heading.
3. Short explanation.
4. Companion prototype line.
5. Embedded briefing.

The companion line should use the final Vercel URLs:

- Prediction Trust Card: `https://prediction-trust-card.vercel.app`
- Prediction Eval Harness: `https://prediction-eval-harness.vercel.app`

This keeps the first viewport focused and avoids implying that the recipient should inspect the
repo before judging the prototype.

## One-pager PDF

Update `takehome-packaging/note-onepager.md` so the top link block becomes:

- `The V1`: live briefing only.
- `Companions`: Prediction Trust Card and Prediction Eval Harness.

Remove repo and walkthrough references from the one-pager. Export the result to
`takehome-packaging/vcbrief-note.pdf` and attach that PDF to the email.

Because `takehome-packaging/` is ignored, the PDF is a local send artifact. It should not be
required for Vercel deployment.

## Email Draft

Update `takehome-packaging/joey-message.md` to say that the `vcbrief` link opens the actual
briefing the agent emails a partner, with the two companion prototypes linked from the page.

Remove the GitHub repo and three-minute walkthrough language. Keep:

- The honest timing note.
- The attached one-page note.
- The invitation to walk through the work live if useful.

The final email should include the `vcbrief` URL and the PDF attachment. The companion prototype
URLs are discoverable from the page and the attached note.

## Deploy Checklist

Update `takehome-packaging/deploy-plan.md` around this send order:

1. Deploy or claim `prediction-trust-card.vercel.app`.
2. Deploy or claim `prediction-eval-harness.vercel.app`.
3. Update `site/index.html` with the two companion URLs and no repo or walkthrough pills.
4. Deploy `site/` as `vcbrief.vercel.app`.
5. Export `takehome-packaging/note-onepager.md` to `takehome-packaging/vcbrief-note.pdf`.
6. Click-test all three Vercel URLs in an incognito window.
7. Open the PDF and confirm it contains no repo or walkthrough links.
8. Send the email with the `vcbrief` URL and attached PDF.

The existing repo-level `vercel.json` points at `public/**`, while the take-home wrapper lives in
`site/`. The Vercel project for the hero link should use `site/` as the root directory, or the
deployment config should be changed deliberately so the public alias serves the wrapper page rather
than the raw email preview.

## Verification

Before handoff:

- Run `pytest -q`.
- Check `site/index.html` for no GitHub repo URL and no walkthrough placeholder.
- Check `takehome-packaging/note-onepager.md` and `takehome-packaging/joey-message.md` for no
  GitHub repo or walkthrough language.
- Verify `site/index.html` links to the final trust card and eval harness URLs.
- Open the generated PDF and inspect the link block.
- Click all three Vercel URLs in an incognito window.

## Follow-up Explainer Video

The explainer video is a follow-up polish pass, not a send blocker.

Direction:

- Style: old-school "How It Works" training-film energy, funny but not goofy.
- Length: 5-7 short scenes.
- Image model: GPT Image 2 via Higgsfield CLI model `gpt_image_2`.
- Motion model: Seedance 2.0 via Higgsfield CLI model `seedance_2_0`.
- Still format: 16:9 storyboard images.
- Motion defaults: `duration=5`, `resolution=720p` or `1080p`, `genre=comedy`,
  `generate_audio=false`.

Suggested beats:

1. The partner faces a wall of Crunchbase-shaped signals.
2. The agent sorts noise into ranked movement.
3. The rubric decomposes the score into evidence.
4. The LLM narrates only after the numbers are computed.
5. Send guardrails prevent accidental email.
6. The Trust Card and Eval Harness explain why the trust layer exists.
7. The partner gets a concise briefing instead of homework.

Use `higgsfield generate cost` before any media generation, then generate only after the three
prototype links are live.
