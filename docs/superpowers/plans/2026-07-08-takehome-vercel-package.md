# Take-home Vercel Package Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Remove repo and walkthrough links, prepare the three-link Vercel take-home package, and produce the local PDF attachment.

**Architecture:** Keep `site/` as the public hero deployment for `vcbrief.vercel.app`, with two companion Vercel URLs linked from the wrapper page. Keep `takehome-packaging/` as local send material because it is gitignored, and export the one-pager PDF locally. Deploy the explainer video later as a separate polish pass.

**Tech Stack:** Static HTML, existing Python/pytest suite, Vercel static deployments, macOS Google Chrome headless PDF export, Higgsfield CLI later for GPT Image 2 and Seedance 2.0.

## Global Constraints

- Preferred Vercel aliases are exactly `vcbrief.vercel.app`, `prediction-trust-card.vercel.app`, and `prediction-eval-harness.vercel.app`.
- Remove GitHub repo and three-minute walkthrough links from the public wrapper and send package.
- Keep the email agent prototype as the hero artifact.
- Attach `takehome-packaging/vcbrief-note.pdf` to the final email.
- Do not require a walkthrough or explainer video for the first send.
- Do not expose the repo link unless the recipient asks for implementation details.
- Do not commit `takehome-packaging/` artifacts unless the ignore policy changes intentionally.
- Do not generate GPT Image 2 or Seedance 2.0 media during this package-deploy pass.
- Preserve unrelated dirty worktree changes.

---

## File Structure

- Modify: `site/index.html`
  - Responsibility: public wrapper page for the email agent prototype.
  - Commit status: commit this file after verification.
- Modify local-only: `takehome-packaging/note-onepager.md`
  - Responsibility: source text for the attached PDF.
  - Commit status: do not commit because `takehome-packaging/` is ignored.
- Modify local-only: `takehome-packaging/joey-message.md`
  - Responsibility: final email draft.
  - Commit status: do not commit because `takehome-packaging/` is ignored.
- Modify local-only: `takehome-packaging/deploy-plan.md`
  - Responsibility: local send/deploy checklist.
  - Commit status: do not commit because `takehome-packaging/` is ignored.
- Generate local-only: `takehome-packaging/vcbrief-note.html`
  - Responsibility: printable intermediate for the PDF.
  - Commit status: do not commit because `takehome-packaging/` is ignored.
- Generate local-only: `takehome-packaging/vcbrief-note.pdf`
  - Responsibility: PDF attachment for the email.
  - Commit status: do not commit because `takehome-packaging/` is ignored.

---

### Task 1: Clean Public Wrapper Links

**Files:**
- Modify: `site/index.html`
- Test: shell checks plus `pytest -q`

**Interfaces:**
- Consumes: static wrapper structure in `site/index.html`.
- Produces: public page with only companion prototype links, using `https://prediction-trust-card.vercel.app` and `https://prediction-eval-harness.vercel.app`.

- [ ] **Step 1: Inspect the current link block**

Run:

```bash
sed -n '44,62p' site/index.html
```

Expected: output includes the `.links` block with the GitHub repo pill and `VIDEO_URL_PLACEHOLDER`, plus the companion line with `TRUST_CARD_URL_PLACEHOLDER` and `HARNESS_URL_PLACEHOLDER`.

- [ ] **Step 2: Remove the unused pill styles and tighten companion spacing**

In `site/index.html`, replace this CSS block:

```html
  .links{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
  .pill{display:inline-block;font-size:12.5px;font-weight:600;color:var(--blue);
        background:#eef4ff;border:1px solid #d7e5ff;border-radius:99px;
        padding:5px 12px;text-decoration:none}
  .pill:hover{background:#e2edff}
  .companions{font-size:12.5px;color:var(--faint);margin:0 0 22px}
```

with:

```html
  .companions{font-size:12.5px;color:var(--faint);margin:0 0 22px}
```

- [ ] **Step 3: Remove the pill row and fill companion URLs**

In `site/index.html`, replace this HTML block:

```html
  <div class="links">
    <a class="pill" href="https://github.com/seanwinslow28/crunchbase-prototype-email-agent" target="_blank" rel="noopener">GitHub repo: spec, guardrails &amp; tests</a>
    <a class="pill" href="VIDEO_URL_PLACEHOLDER" target="_blank" rel="noopener">3-minute walkthrough</a>
  </div>
  <p class="companions">Companion prototypes from the same thread:
    <a href="TRUST_CARD_URL_PLACEHOLDER" target="_blank" rel="noopener">Prediction Trust Card</a> (makes one prediction defensible) ·
    <a href="HARNESS_URL_PLACEHOLDER" target="_blank" rel="noopener">Prediction Eval Harness</a> (keeps the whole system honest)</p>
```

with:

```html
  <p class="companions">Companion prototypes from the same thread:
    <a href="https://prediction-trust-card.vercel.app" target="_blank" rel="noopener">Prediction Trust Card</a> (makes one prediction defensible) ·
    <a href="https://prediction-eval-harness.vercel.app" target="_blank" rel="noopener">Prediction Eval Harness</a> (keeps the whole system honest)</p>
```

- [ ] **Step 4: Verify removed public links**

Run:

```bash
rg -n "github.com|GitHub repo|VIDEO_URL_PLACEHOLDER|3-minute walkthrough|TRUST_CARD_URL_PLACEHOLDER|HARNESS_URL_PLACEHOLDER|class=\"links\"|class=\"pill\"" site/index.html
```

Expected: no output and exit code `1`.

- [ ] **Step 5: Verify companion URLs exist**

Run:

```bash
rg -n "https://prediction-trust-card.vercel.app|https://prediction-eval-harness.vercel.app" site/index.html
```

Expected: two matches in the companion paragraph.

- [ ] **Step 6: Run the offline suite**

Run:

```bash
pytest -q
```

Expected: all tests pass.

- [ ] **Step 7: Commit the public wrapper change**

Run:

```bash
git add site/index.html
git commit -m "fix(site): link only companion Vercel prototypes"
```

Expected: one commit containing only `site/index.html`. Do not stage `takehome-packaging/` files or unrelated dirty files.

---

### Task 2: Update Local One-pager Source

**Files:**
- Modify local-only: `takehome-packaging/note-onepager.md`
- Test: shell checks for removed links and final URLs

**Interfaces:**
- Consumes: local markdown one-pager.
- Produces: markdown source for `takehome-packaging/vcbrief-note.pdf`.

- [ ] **Step 1: Inspect the current top link block**

Run:

```bash
sed -n '1,14p' takehome-packaging/note-onepager.md
```

Expected: output includes repo and `3-min walkthrough` links.

- [ ] **Step 2: Replace the top link block**

In `takehome-packaging/note-onepager.md`, replace:

```markdown
**The V1:** [Live briefing](VCBRIEF_URL) · [Repo](https://github.com/seanwinslow28/crunchbase-prototype-email-agent) · [3-min walkthrough](VIDEO_URL)
**Companions:** [Prediction Trust Card](TRUST_URL) · [Prediction Eval Harness](HARNESS_URL)
```

with:

```markdown
**The V1:** [Live briefing](https://vcbrief.vercel.app)
**Companions:** [Prediction Trust Card](https://prediction-trust-card.vercel.app) · [Prediction Eval Harness](https://prediction-eval-harness.vercel.app)
```

- [ ] **Step 3: Remove the public repo-process sentence from the next section**

In the "What's next" section, replace this paragraph:

```markdown
process trail (research brief, PRD, red-team, audited intent spec, test-first plan) is in the
repo's docs folder, built with the agentic skill stack I described in our conversations: the
open-source superpowers library for brainstorming and test-first execution, plus my own
intent-audit MCP and discovery tooling. EXPLAIN.md has the full inventory.
```

with:

```markdown
process trail behind the work is the same agentic skill stack I described in our conversations:
the open-source superpowers library for brainstorming and test-first execution, plus my own
intent-audit MCP and discovery tooling.
```

- [ ] **Step 4: Verify the one-pager has no repo or walkthrough links**

Run:

```bash
rg -n "github.com|Repo|3-min walkthrough|walkthrough|VIDEO_URL|TRUST_URL|HARNESS_URL|VCBRIEF_URL|EXPLAIN.md|repo's docs" takehome-packaging/note-onepager.md
```

Expected: no output and exit code `1`.

- [ ] **Step 5: Verify final links are present**

Run:

```bash
rg -n "https://vcbrief.vercel.app|https://prediction-trust-card.vercel.app|https://prediction-eval-harness.vercel.app" takehome-packaging/note-onepager.md
```

Expected: three matches.

- [ ] **Step 6: Do not commit**

Run:

```bash
git check-ignore -v takehome-packaging/note-onepager.md
```

Expected: output shows `.gitignore` ignores `takehome-packaging/`. Do not stage this file.

---

### Task 3: Update Local Email Draft And Deploy Checklist

**Files:**
- Modify local-only: `takehome-packaging/joey-message.md`
- Modify local-only: `takehome-packaging/deploy-plan.md`
- Test: shell checks for removed links, final URLs, and follow-up video wording

**Interfaces:**
- Consumes: local email and deploy checklist drafts.
- Produces: send copy and checklist matching the approved three-link package.

- [ ] **Step 1: Replace the Joey email body**

Replace the full contents of `takehome-packaging/joey-message.md` with:

```markdown
# Email to Joey (send after go/no-go checklist clears)

Subject: Take-home V1: the VC briefing agent

Hi Joey,

Here's the V1: [vcbrief.vercel.app](https://vcbrief.vercel.app). That link opens the actual
briefing the agent emails a partner (synthetic data), with two companion prototypes linked at the
top: the Prediction Trust Card and the Prediction Eval Harness. I've attached a one-page note on
what I built, the decisions I made, and what I deliberately left out.

One honest framing note: the spec work behind this came out of my panel prep, so the half day went
where it should, turning the plan into a working, tested agent and running a discovery pass on what
investors actually want from a daily brief. Happy to walk through any of it live if useful. Thanks
again to you and the team for a genuinely fun process.

Best,
Sean

---
Attachment: vcbrief-note.pdf
Checklist before hitting send: all three Vercel URLs resolve, PDF attached, links tested in
incognito, PDF opens cleanly.
```

- [ ] **Step 2: Replace the deploy checklist**

Replace the full contents of `takehome-packaging/deploy-plan.md` with:

```markdown
# Take-home deploy plan (local checklist — never commit this folder)

Goal: three clickable Vercel URLs plus an attached one-page PDF. No repo link and no walkthrough
video in the first send.

## 1. Companion prototypes

- [ ] Deploy or claim `prediction-trust-card.vercel.app` from `/Users/seanwinslow/Code-Brain/crunchbase-trust-card`
- [ ] Deploy or claim `prediction-eval-harness.vercel.app` from `/Users/seanwinslow/Code-Brain/crunchbase-eval-harness`
- [ ] Trust-card check: all three companies toggle; Orrery shows overconfident state
- [ ] Harness check: the JSON fetch works over HTTP, and the embedded fallback still renders

## 2. The V1 link — vcbrief briefing page

- [ ] Copy the fresh `out/digest_preview.html` to `site/briefing.html` only if the briefing content changed intentionally
- [ ] Confirm `site/index.html` has no GitHub repo pill and no walkthrough pill
- [ ] Confirm `site/index.html` links to `https://prediction-trust-card.vercel.app`
- [ ] Confirm `site/index.html` links to `https://prediction-eval-harness.vercel.app`
- [ ] Deploy the `site/` directory as `vcbrief.vercel.app`
- [ ] Click-test: page loads, iframe sizes itself, both companion links resolve, mobile width OK

## 3. The note PDF

- [ ] Confirm `takehome-packaging/note-onepager.md` has no repo or walkthrough links
- [ ] Export `takehome-packaging/note-onepager.md` to `takehome-packaging/vcbrief-note.pdf`
- [ ] Open the PDF and check the top link block
- [ ] Attach `takehome-packaging/vcbrief-note.pdf` to Joey's email

## 4. Final send

- [ ] Open all three Vercel URLs in an incognito window
- [ ] Open all three Vercel URLs on phone width
- [ ] Open the PDF locally
- [ ] Paste the final email from `takehome-packaging/joey-message.md`
- [ ] Attach `takehome-packaging/vcbrief-note.pdf`
- [ ] Send

## 5. Follow-up explainer video (not a send blocker)

- [ ] Write a 5-7 scene old-school "How It Works" storyboard
- [ ] Cost GPT Image 2 still generation with `higgsfield generate cost gpt_image_2`
- [ ] Cost Seedance 2.0 motion generation with `higgsfield generate cost seedance_2_0`
- [ ] Generate media only after the three prototype links are live
```

- [ ] **Step 3: Verify local send files have no repo or walkthrough send language**

Run:

```bash
rg -n "github.com|GitHub repo|3-minute walkthrough|3-min walkthrough|VIDEO_URL|Repo\\]|walkthrough video in the first send" takehome-packaging/joey-message.md takehome-packaging/deploy-plan.md
```

Expected: one match is acceptable only for the deploy-plan sentence `No repo link and no walkthrough video in the first send.` There should be no URL placeholders, GitHub URL, or email copy promising a walkthrough.

- [ ] **Step 4: Verify all three public URLs are present**

Run:

```bash
rg -n "https://vcbrief.vercel.app|prediction-trust-card.vercel.app|prediction-eval-harness.vercel.app" takehome-packaging/joey-message.md takehome-packaging/deploy-plan.md
```

Expected: matches for all three target aliases.

- [ ] **Step 5: Do not commit**

Run:

```bash
git check-ignore -v takehome-packaging/joey-message.md takehome-packaging/deploy-plan.md
```

Expected: output shows `.gitignore` ignores `takehome-packaging/`. Do not stage these files.

---

### Task 4: Generate The Local PDF Attachment

**Files:**
- Create local-only: `takehome-packaging/vcbrief-note.html`
- Create local-only: `takehome-packaging/vcbrief-note.pdf`
- Test: file existence, PDF text extraction if available, manual open

**Interfaces:**
- Consumes: `takehome-packaging/note-onepager.md`.
- Produces: `takehome-packaging/vcbrief-note.pdf` for email attachment.

- [ ] **Step 1: Confirm Google Chrome is available**

Run:

```bash
test -x "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" && echo "Chrome available"
```

Expected:

```text
Chrome available
```

- [ ] **Step 2: Generate printable HTML from the markdown**

Run this exact script:

```bash
python3 - <<'PY'
from pathlib import Path
import html
import re

src = Path("takehome-packaging/note-onepager.md")
out = Path("takehome-packaging/vcbrief-note.html")
lines = src.read_text().splitlines()

def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)
    return text

body = []
for line in lines:
    if not line.strip():
        body.append("")
    elif line.startswith("# "):
        body.append(f"<h1>{inline(line[2:])}</h1>")
    elif line.startswith("## "):
        body.append(f"<h2>{inline(line[3:])}</h2>")
    else:
        body.append(f"<p>{inline(line)}</p>")

doc = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>vcbrief note</title>
<style>
  @page { size: letter; margin: 0.55in; }
  body {
    color: #212b36;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    font-size: 10.5px;
    line-height: 1.35;
  }
  h1 { color: #146aff; font-size: 19px; line-height: 1.15; margin: 0 0 8px; }
  h2 { color: #212b36; font-size: 12.5px; margin: 12px 0 4px; }
  p { margin: 0 0 6px; }
  a { color: #146aff; text-decoration: none; }
  strong { font-weight: 700; }
</style>
</head>
<body>
""" + "\n".join(body) + """
</body>
</html>
"""
out.write_text(doc)
print(out)
PY
```

Expected:

```text
takehome-packaging/vcbrief-note.html
```

- [ ] **Step 3: Print the HTML to PDF**

Run:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless \
  --disable-gpu \
  --print-to-pdf="$(pwd)/takehome-packaging/vcbrief-note.pdf" \
  "file://$(pwd)/takehome-packaging/vcbrief-note.html"
```

Expected: Chrome writes `takehome-packaging/vcbrief-note.pdf`.

- [ ] **Step 4: Verify the PDF exists and is non-empty**

Run:

```bash
ls -lh takehome-packaging/vcbrief-note.pdf
```

Expected: file exists and has a size greater than `0B`.

- [ ] **Step 5: Open the PDF for visual inspection**

Run:

```bash
open takehome-packaging/vcbrief-note.pdf
```

Expected: the PDF opens. Check that the top link block contains only `Live briefing`, `Prediction Trust Card`, and `Prediction Eval Harness`, and no repo or walkthrough links.

- [ ] **Step 6: Do not commit**

Run:

```bash
git check-ignore -v takehome-packaging/vcbrief-note.html takehome-packaging/vcbrief-note.pdf
```

Expected: output shows `.gitignore` ignores `takehome-packaging/`. Do not stage these files.

---

### Task 5: Deploy And Verify The Three Vercel URLs

**Files:**
- No required repo file changes
- Deploy roots:
  - `/Users/seanwinslow/Code-Brain/crunchbase-trust-card`
  - `/Users/seanwinslow/Code-Brain/crunchbase-eval-harness`
  - `/Users/seanwinslow/Code-Brain/crunchbase-prototype-playground/site`

**Interfaces:**
- Consumes: static `index.html` files and the cleaned `site/` wrapper.
- Produces: live public URLs for the email package.

- [ ] **Step 1: Deploy the Prediction Trust Card**

If using the Vercel dashboard:

```text
Import project: /Users/seanwinslow/Code-Brain/crunchbase-trust-card
Framework preset: Other
Root directory: repository root
Project name: prediction-trust-card
Production alias to verify: https://prediction-trust-card.vercel.app
```

If using CLI:

```bash
cd /Users/seanwinslow/Code-Brain/crunchbase-trust-card
npx vercel@latest --prod
```

Expected: Vercel returns a production URL. If the project alias is not `https://prediction-trust-card.vercel.app`, rename the project in Vercel to `prediction-trust-card` or set the alias in the dashboard.

- [ ] **Step 2: Deploy the Prediction Eval Harness**

If using the Vercel dashboard:

```text
Import project: /Users/seanwinslow/Code-Brain/crunchbase-eval-harness
Framework preset: Other
Root directory: repository root
Project name: prediction-eval-harness
Production alias to verify: https://prediction-eval-harness.vercel.app
```

If using CLI:

```bash
cd /Users/seanwinslow/Code-Brain/crunchbase-eval-harness
npx vercel@latest --prod
```

Expected: Vercel returns a production URL. If the project alias is not `https://prediction-eval-harness.vercel.app`, rename the project in Vercel to `prediction-eval-harness` or set the alias in the dashboard.

- [ ] **Step 3: Deploy the vcbrief wrapper from `site/`**

Use the Vercel dashboard:

```text
Import project: /Users/seanwinslow/Code-Brain/crunchbase-prototype-playground
Framework preset: Other
Root directory: site
Project name: vcbrief
Production alias to verify: https://vcbrief.vercel.app
```

If using CLI from the `site/` directory:

```bash
cd /Users/seanwinslow/Code-Brain/crunchbase-prototype-playground/site
npx vercel@latest --prod
```

Expected: Vercel serves `site/index.html`, not repo-root `public/index.html`. If the deployed page shows only the raw email preview, the project root is wrong; set the Vercel root directory to `site`.

- [ ] **Step 4: Verify all three URLs respond**

Run:

```bash
curl -L -I https://vcbrief.vercel.app
curl -L -I https://prediction-trust-card.vercel.app
curl -L -I https://prediction-eval-harness.vercel.app
```

Expected: each command eventually returns an HTTP `200` status.

- [ ] **Step 5: Verify the deployed vcbrief page has no repo or walkthrough links**

Run:

```bash
python3 - <<'PY'
from urllib.request import urlopen
html = urlopen("https://vcbrief.vercel.app", timeout=20).read().decode("utf-8", "replace")
bad = ["github.com", "GitHub repo", "VIDEO_URL_PLACEHOLDER", "3-minute walkthrough", "TRUST_CARD_URL_PLACEHOLDER", "HARNESS_URL_PLACEHOLDER"]
missing = ["https://prediction-trust-card.vercel.app", "https://prediction-eval-harness.vercel.app"]
for token in bad:
    if token in html:
        raise SystemExit(f"bad token still present: {token}")
for token in missing:
    if token not in html:
        raise SystemExit(f"expected token missing: {token}")
print("vcbrief deployed page is link-clean")
PY
```

Expected:

```text
vcbrief deployed page is link-clean
```

- [ ] **Step 6: Manual browser verification**

Open:

```bash
open https://vcbrief.vercel.app
open https://prediction-trust-card.vercel.app
open https://prediction-eval-harness.vercel.app
```

Expected:

- `vcbrief` shows the wrapper page and embedded briefing.
- Trust Card loads and company toggles work.
- Eval Harness loads and its visible sample/evaluation output renders.

---

### Task 6: Final Local Send Readiness Check

**Files:**
- Reads: `site/index.html`
- Reads local-only: `takehome-packaging/note-onepager.md`
- Reads local-only: `takehome-packaging/joey-message.md`
- Reads local-only: `takehome-packaging/deploy-plan.md`
- Reads local-only: `takehome-packaging/vcbrief-note.pdf`

**Interfaces:**
- Consumes: completed tasks 1-5.
- Produces: go/no-go signal for sending the email.

- [ ] **Step 1: Check working tree before final send**

Run:

```bash
git status --short
```

Expected: committed `site/index.html` change is absent from status. Existing unrelated dirty files may still appear. `takehome-packaging/` files should not appear because they are ignored.

- [ ] **Step 2: Run final local token scan**

Run:

```bash
rg -n "github.com|GitHub repo|VIDEO_URL_PLACEHOLDER|TRUST_CARD_URL_PLACEHOLDER|HARNESS_URL_PLACEHOLDER|VCBRIEF_URL|TRUST_URL|HARNESS_URL|3-minute walkthrough|3-min walkthrough" site/index.html takehome-packaging/note-onepager.md takehome-packaging/joey-message.md
```

Expected: no output and exit code `1`.

- [ ] **Step 3: Confirm PDF is ready to attach**

Run:

```bash
ls -lh takehome-packaging/vcbrief-note.pdf
```

Expected: the file exists and is non-empty.

- [ ] **Step 4: Copy final email source into the mail client**

Open the email draft:

```bash
sed -n '1,40p' takehome-packaging/joey-message.md
```

Expected: email mentions `https://vcbrief.vercel.app`, attached one-page note, and two companion prototypes linked from the page. Attach `takehome-packaging/vcbrief-note.pdf` before sending.

---

### Task 7: Capture Follow-up Explainer Video Prep Without Generating Media

**Files:**
- Modify local-only: `takehome-packaging/deploy-plan.md`
- Optional create local-only: `takehome-packaging/explainer-video-outline.md`

**Interfaces:**
- Consumes: approved follow-up direction from the design spec.
- Produces: a non-blocking video prep note for after the send.

- [ ] **Step 1: Create the follow-up outline**

Create `takehome-packaging/explainer-video-outline.md` with:

```markdown
# vcbrief Explainer Video Follow-up

Status: follow-up polish, not a send blocker.

Style: old-school "How It Works" training-film energy, funny but not goofy.
Length: 5-7 short scenes.
Image model: `gpt_image_2` via Higgsfield CLI.
Motion model: `seedance_2_0` via Higgsfield CLI.
Format: 16:9 stills, then 5-second motion clips.
Motion defaults: `duration=5`, `resolution=720p` or `1080p`, `genre=comedy`, `generate_audio=false`.

## Beats

1. A VC partner faces a wall of Crunchbase-shaped signals.
2. The agent sorts the noise into ranked movement.
3. The rubric decomposes the score into evidence.
4. The LLM narrates only after the numbers are computed.
5. Send guardrails prevent accidental email.
6. The Trust Card and Eval Harness explain why the trust layer exists.
7. The partner gets a concise briefing instead of homework.

## Cost-before-generate commands

    higgsfield generate cost gpt_image_2 \
      --prompt "16:9 old-school training film storyboard frame, VC partner overwhelmed by a wall of company signals, tasteful product explainer humor" \
      --aspect_ratio 16:9 \
      --quality medium \
      --resolution 1k

    higgsfield generate cost seedance_2_0 \
      --prompt "old-school training film style explainer motion, gentle camera push, clean graphic overlays, funny but professional" \
      --aspect_ratio 16:9 \
      --duration 5 \
      --resolution 720p \
      --genre comedy \
      --generate_audio false
```

- [ ] **Step 2: Confirm no media was generated**

Run:

```bash
find takehome-packaging -maxdepth 1 -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.png' -o -iname '*.jpg' -o -iname '*.webp' \) -print
```

Expected: no output unless those files existed before this plan. Do not run `higgsfield generate create` during the package-deploy pass.

- [ ] **Step 3: Do not commit**

Run:

```bash
git check-ignore -v takehome-packaging/explainer-video-outline.md
```

Expected: output shows `.gitignore` ignores `takehome-packaging/`. Do not stage this file.
