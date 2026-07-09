# Email Agent Explainer Video Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce and publish a 60-75 second vintage animated explainer video that shows the PM problem-solving logic behind `vcbrief`.

**Architecture:** Treat the script as the source of truth, then generate one approved keyframe per scene, animate those keyframes, generate voiceover/music, assemble locally, and publish the final MP4 on `site/explainer.html`. The main `vcbrief` page gets one pill labeled `Email Agent Explainer Video` linking to the second page. All media-generation steps are gated by cost estimation and user approval before spend.

**Tech Stack:** Static HTML in `site/`, Higgsfield CLI models `gpt_image_2`, `seedance_2_0`, `text2speech_v2`, and `sonilo_music`, local `ffmpeg`/`ffprobe` for assembly and compression, Python 3 for contact sheets and HTML checks, pytest for repo verification, Vercel CLI for deployment.

## Global Constraints

- Create a 60-75 second sendable explainer video.
- Make Sean's PM skills explicit through the story: problem discovery, problem selection, tradeoff discipline, scoped V1 execution, trust-first architecture, and production-minded guardrails.
- Use a Rubberhose + Instructional Hybrid visual style.
- Use a vintage instructional narrator and jaunty vintage training-film music bed.
- Publish the video on a second static page at `https://vcbrief.vercel.app/explainer.html`.
- Link to that page from the main `vcbrief` page with one pill labeled exactly `Email Agent Explainer Video`.
- Do not make a conventional click-through product demo.
- Do not turn the video into a GitHub or code walkthrough.
- Do not make the humor louder than the PM/product argument.
- Do not add GitHub links to the public package.
- Do not generate media until the script, scene plan, and prompts are approved.
- Closing line must be exactly: `He's got tomorrow's news... in today's inbox.`
- Final scene hero card must read exactly: `Micro-Industries ↗`.
- Stop and ask for user approval after Higgsfield cost estimates before spending credits.
- Stop and ask for user review after keyframes are generated before animating.

---

## File Structure

- Create: `takehome-packaging/explainer/script.md`
  - Responsibility: source-of-truth script, scene plan, VO lines, labels, and prompt notes.
  - Commit status: ignored through `takehome-packaging/`; do not commit unless ignore policy changes.
- Create: `takehome-packaging/explainer/prompts/keyframes.md`
  - Responsibility: GPT Image 2 prompts and cost-estimation commands.
  - Commit status: ignored.
- Create: `takehome-packaging/explainer/prompts/motion.md`
  - Responsibility: Seedance 2.0 motion prompts and cost-estimation commands.
  - Commit status: ignored.
- Create: `takehome-packaging/explainer/prompts/audio.md`
  - Responsibility: narrator and music prompts.
  - Commit status: ignored.
- Create: `takehome-packaging/explainer/assets/keyframes/`
  - Responsibility: downloaded/generated keyframe images.
  - Commit status: ignored.
- Create: `takehome-packaging/explainer/assets/clips/`
  - Responsibility: downloaded/generated motion clips.
  - Commit status: ignored.
- Create: `takehome-packaging/explainer/assets/audio/`
  - Responsibility: generated voiceover, music bed, and mixed audio.
  - Commit status: ignored.
- Create: `takehome-packaging/explainer/final/vcbrief-explainer.mp4`
  - Responsibility: final local video export.
  - Commit status: ignored unless the final compressed MP4 is intentionally copied into `site/assets/`.
- Create if final MP4 is small enough: `site/assets/vcbrief-explainer.mp4`
  - Responsibility: static video asset served by Vercel.
- Create: `site/explainer.html`
  - Responsibility: public video page.
- Modify: `site/index.html`
  - Responsibility: add the `Email Agent Explainer Video` pill.
- Modify or add tests: `tests/test_site_static.py`
  - Responsibility: verify the explainer page and main-page pill.

---

### Task 1: Create The Script And Prompt Workspace

**Files:**
- Create local-only: `takehome-packaging/explainer/script.md`
- Create local-only: `takehome-packaging/explainer/prompts/keyframes.md`
- Create local-only: `takehome-packaging/explainer/prompts/motion.md`
- Create local-only: `takehome-packaging/explainer/prompts/audio.md`
- Create local-only directories under `takehome-packaging/explainer/assets/`

**Interfaces:**
- Consumes: `docs/superpowers/specs/2026-07-08-email-agent-explainer-video-design.md`
- Produces: approved scene/script source used by every media-generation task.

- [ ] **Step 1: Create the local workspace directories**

Run:

```bash
mkdir -p \
  takehome-packaging/explainer/prompts \
  takehome-packaging/explainer/assets/keyframes \
  takehome-packaging/explainer/assets/clips \
  takehome-packaging/explainer/assets/audio \
  takehome-packaging/explainer/final
```

Expected: command exits `0`.

- [ ] **Step 2: Write the script file**

Create `takehome-packaging/explainer/script.md` with:

```markdown
# vcbrief Email Agent Explainer Script

Target: 60-75 seconds.
Visual style: Rubberhose + Instructional Hybrid.
Voice: vintage instructional narrator.
Music: jaunty vintage training-film bed.

## Scene 1: The Problem

Visual beat: A VC partner is buried under raw updates, alerts, black-box scores, and newsletter stacks.
On-screen label: Problem: signal disguised as homework.
PM skill: User problem framing.
Voiceover: Here we observe the modern VC partner, surrounded by helpful updates and somehow less helped. Every alert promises signal. Many deliver homework.
Image prompt notes: partner at desk, piles of updates, black-box score arrows, cartoon overwhelm, no logos.
Motion prompt notes: slow push through alert stacks toward the partner; paper and score bubbles wobble.

## Scene 2: The PM Diagnosis

Visual beat: Our product manager stops a dashboard conveyor belt and points to a sign that reads "What must the partner trust?"
On-screen label: Ask the right question first.
PM skill: Discovery and problem selection.
Voiceover: Our product manager resists the ancient temptation to build another dashboard. First, he asks what the partner must trust before acting.
Image prompt notes: cartoon PM pulls brake on dashboard conveyor, sign with question, vintage safety poster composition.
Motion prompt notes: conveyor belt slows to a stop; PM points at sign; labels pop in.

## Scene 3: The Scope Cut

Visual beat: Three tempting but deferred machines appear: CRM Maze, Live API Ceremony, Unvalidated Model. The PM pulls a big lever labeled V1.
On-screen label: Cut what does not prove the thesis.
PM skill: Tradeoff discipline and half-day scoping.
Voiceover: The loudest problems are real. Stale data. CRM workflow. Live integrations. But a V1 must prove one thing, not impersonate a roadmap.
Image prompt notes: three overcomplicated machines, PM with lever V1, humorous warning labels, rubberhose limbs.
Motion prompt notes: machines rattle, PM pulls V1 lever, unnecessary machines dim.

## Scene 4: The Solution Machine

Visual beat: The VCBrief-O-Matic accepts watchlist signals and outputs ranked movement, action chips, evidence, and trust reads.
On-screen label: Evidence in. Briefing out.
PM skill: Turning the problem into a coherent workflow.
Voiceover: So the machine watches a portfolio, ranks what changed, adds the "so what," and shows the evidence behind every score.
Image prompt notes: VCBrief-O-Matic machine, inputs labeled funding/headcount/markets, outputs action/evidence/trust.
Motion prompt notes: inputs feed into machine, output cards slide out in order.

## Scene 5: The Guardrails

Visual beat: A safety poster shows three rules: Rubric counts, LLM narrates, Three gates to send.
On-screen label: Do not let the LLM count.
PM skill: Production-minded agent design.
Voiceover: For safety, the rubric counts, the LLM narrates, and any invented number is rejected before it reaches an inbox.
Image prompt notes: workplace safety poster, stern cartoon narrator pointer, three rules, red stamp "No invented numbers".
Motion prompt notes: each rule stamps onto poster; invented number gets rejected with a rubber stamp.

## Scene 6: The Trust Layer

Visual beat: Two sibling machines feed confidence into the briefing: Prediction Trust Card and Prediction Eval Harness.
On-screen label: Trust is a product layer.
PM skill: Systems thinking across product surfaces.
Voiceover: The companion tools handle the trust layer: one makes a prediction defensible, the other checks whether the system stays honest.
Image prompt notes: two sibling machines connected by tubes to email briefing, labels Prediction Trust Card and Eval Harness.
Motion prompt notes: confidence meters flow from sibling machines into the briefing card.

## Scene 7: Tomorrow's News

Visual beat: The VC partner opens the final condensed morning email. The hero card reads "Micro-Industries ↗". The partner smiles and gives a thumbs up.
On-screen label: Micro-Industries ↗.
PM skill: Delivering a simple decision moment from complex data.
Voiceover: And now the partner opens one concise morning briefing, spots the market forming early, and smiles. He's got tomorrow's news... in today's inbox.
Image prompt notes: partner reading clean email, hero card Micro-Industries ↗, thumbs up, warm vintage ending frame.
Motion prompt notes: email opens, Micro-Industries card glows, partner gives thumbs up, final title card lands on closing line.

## Voiceover Word Count

Approximate words: 151.
```

- [ ] **Step 3: Verify required script phrases**

Run:

```bash
rg -n "our product manager|Micro-Industries ↗|He's got tomorrow's news\\.\\.\\. in today's inbox|Do not let the LLM count|Trust is a product layer" takehome-packaging/explainer/script.md
```

Expected: matches for all five required phrases.

- [ ] **Step 4: Confirm workspace is ignored**

Run:

```bash
git check-ignore -v takehome-packaging/explainer/script.md
```

Expected: `.gitignore:11:takehome-packaging/` output.

- [ ] **Step 5: Stop for script review**

Send the user:

```text
Script draft is ready at takehome-packaging/explainer/script.md. Please review the voiceover and scene beats before I write generation prompts.
```

Expected: user approves or requests edits before Task 2.

---

### Task 2: Write Keyframe, Motion, And Audio Prompts

**Files:**
- Modify local-only: `takehome-packaging/explainer/prompts/keyframes.md`
- Modify local-only: `takehome-packaging/explainer/prompts/motion.md`
- Modify local-only: `takehome-packaging/explainer/prompts/audio.md`

**Interfaces:**
- Consumes: approved `takehome-packaging/explainer/script.md`
- Produces: exact Higgsfield prompts and cost-estimation commands.

- [ ] **Step 1: Create the keyframe prompt file**

Create `takehome-packaging/explainer/prompts/keyframes.md` with:

````markdown
# GPT Image 2 Keyframe Prompts

Shared style clause for every prompt:

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism
```

## Cost Estimate

```bash
higgsfield generate cost gpt_image_2 \
  --prompt "16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. Scene 1: A VC partner buried under raw updates, alerts, black-box scores, and newsletter stacks. On-screen label: Problem: signal disguised as homework." \
  --aspect_ratio 16:9 \
  --quality medium \
  --resolution 1k
```

Run the cost command once, multiply by 7, and ask for approval before generation.

## Scene Prompts

### Scene 1

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. A VC partner sits at a desk buried under raw updates, alert cards, black-box score arrows, and newsletter stacks. The partner looks overwhelmed but sympathetic. On-screen label: Problem: signal disguised as homework.
```

### Scene 2

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. Our product manager character stops a conveyor belt carrying generic dashboards. He points to a large sign that reads: What must the partner trust? On-screen label: Ask the right question first.
```

### Scene 3

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. Three overcomplicated machines labeled CRM Maze, Live API Ceremony, and Unvalidated Model rattle in the background. The product manager pulls a big lever labeled V1. On-screen label: Cut what does not prove the thesis.
```

### Scene 4

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. A cheerful VCBrief-O-Matic machine accepts inputs labeled Funding, Headcount, Markets, Watchlist. It outputs ranked cards labeled Action, Evidence, Trust. On-screen label: Evidence in. Briefing out.
```

### Scene 5

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. A vintage workplace safety poster with three rules: Rubric counts, LLM narrates, Three gates to send. A red stamp says No invented numbers. On-screen label: Do not let the LLM count.
```

### Scene 6

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. Two sibling machines labeled Prediction Trust Card and Eval Harness feed confidence meters into the email briefing machine through cartoon tubes. On-screen label: Trust is a product layer.
```

### Scene 7

```text
16:9 frame for a 60-75 second explainer video, Rubberhose + Instructional Hybrid style, 1930s rubberhose cartoon character design mixed with 1950s instructional film diagrams, thick black ink outlines, warm cream paper background, limited palette of cream black blue green red, dry PM humor, professional product explainer, vintage safety-film composition, clean readable labels, no real company logos, no GitHub imagery, no code editor, no photorealism. The VC partner opens a clean condensed morning email. The hero card reads Micro-Industries ↗. The partner smiles and gives a thumbs up. On-screen label: He's got tomorrow's news... in today's inbox.
```
````

- [ ] **Step 2: Create the motion prompt file**

Create `takehome-packaging/explainer/prompts/motion.md` with:

````markdown
# Seedance 2.0 Motion Prompts

Use `generate_audio=false` for every clip. Motion should be subtle and stable.

## Cost Estimate

```bash
higgsfield generate cost seedance_2_0 \
  --prompt "Rubberhose + Instructional Hybrid animated explainer, subtle vintage film motion, gentle camera push, paper texture flicker, clear readable labels, professional and funny, no audio" \
  --aspect_ratio 16:9 \
  --duration 9 \
  --resolution 720p \
  --genre comedy \
  --generate_audio false
```

Run the cost command once, multiply by 7, and ask for approval before generation.

## Scene Motion Prompts

1. Slow push through alert stacks toward the overwhelmed VC partner; papers flutter; black-box score arrows bob; preserve readable label text.
2. Conveyor belt carrying dashboards slows to a stop; product manager points to the trust question sign; labels pop in gently.
3. Overcomplicated machines rattle and dim as the PM pulls the V1 lever; the chosen path glows.
4. Funding, headcount, markets, and watchlist inputs feed into the VCBrief-O-Matic; ranked cards slide out neatly.
5. Safety rules stamp onto the poster one by one; an invented number is rejected with a red stamp; preserve readable labels.
6. Trust Card and Eval Harness meters pulse into the briefing machine through cartoon tubes; confidence becomes visible.
7. Email opens; Micro-Industries ↗ card glows; partner smiles and gives thumbs up; final title text settles cleanly.
````

- [ ] **Step 3: Create the audio prompt file**

Create `takehome-packaging/explainer/prompts/audio.md` with:

````markdown
# Audio Prompts

## Voiceover

Model: `text2speech_v2`
Provider: `seed_speech`
Voice: `Sterling`
Voice ID: `dc382508-c8bd-443c-8cb2-46e57b8d2e6f`
Voice type: `preset`

```bash
higgsfield generate cost text2speech_v2 \
  --model seed_speech \
  --voice_id dc382508-c8bd-443c-8cb2-46e57b8d2e6f \
  --voice_type preset \
  --prompt "$(python3 - <<'PY'
from pathlib import Path
import re
text = Path('takehome-packaging/explainer/script.md').read_text()
lines = re.findall(r'^Voiceover: (.+)$', text, flags=re.MULTILINE)
print(' '.join(lines))
PY
)"
```

## Music Bed

Model: `sonilo_music`
Duration: `75`

```bash
higgsfield generate cost sonilo_music \
  --duration 75 \
  --prompt "jaunty 1950s corporate training film instrumental bed, pizzicato strings, light woodwinds, brushed percussion, small brass stabs, warm mono vintage texture, upbeat but unobtrusive under narration, no vocals"
```
````

- [ ] **Step 4: Verify prompt files contain required labels**

Run:

```bash
rg -n "Micro-Industries ↗|Email Agent Explainer Video|Do not let the LLM count|Trust is a product layer|He's got tomorrow's news\\.\\.\\. in today's inbox|gpt_image_2|seedance_2_0|text2speech_v2|sonilo_music" takehome-packaging/explainer
```

Expected: matches across script and prompt files.

- [ ] **Step 5: Stop for prompt review**

Send the user:

```text
Generation prompts are ready under takehome-packaging/explainer/prompts/. Please review before I estimate costs.
```

Expected: user approves or requests edits before Task 3.

---

### Task 3: Estimate Media Generation Cost And Stop

**Files:**
- Read local-only: `takehome-packaging/explainer/prompts/keyframes.md`
- Read local-only: `takehome-packaging/explainer/prompts/motion.md`
- Read local-only: `takehome-packaging/explainer/prompts/audio.md`

**Interfaces:**
- Consumes: approved prompts.
- Produces: explicit cost estimates and a user approval gate.

- [ ] **Step 1: Estimate one GPT Image 2 keyframe**

Run the exact `higgsfield generate cost gpt_image_2` command from `takehome-packaging/explainer/prompts/keyframes.md`.

Expected: CLI prints a credit/cost estimate. Record the output.

- [ ] **Step 2: Estimate one Seedance 2.0 motion clip**

Run the exact `higgsfield generate cost seedance_2_0` command from `takehome-packaging/explainer/prompts/motion.md`.

Expected: CLI prints a credit/cost estimate. Record the output.

- [ ] **Step 3: Estimate voiceover**

Run the exact `higgsfield generate cost text2speech_v2` command from `takehome-packaging/explainer/prompts/audio.md`.

Expected: CLI prints a credit/cost estimate. Record the output.

- [ ] **Step 4: Estimate music bed**

Run the exact `higgsfield generate cost sonilo_music` command from `takehome-packaging/explainer/prompts/audio.md`.

Expected: CLI prints a credit/cost estimate. Record the output.

- [ ] **Step 5: Stop for spend approval**

Send the user:

```text
Cost estimates are ready. I captured the raw CLI output from:
- one GPT Image 2 keyframe estimate, multiplied by 7 keyframes
- one Seedance 2.0 motion estimate, multiplied by 7 clips
- one text2speech_v2 estimate
- one sonilo_music estimate

Please review the raw estimates above and approve generation spend before I run any create jobs.
```

Expected: do not run `higgsfield generate create` until the user approves.

---

### Task 4: Generate And Review Keyframes

**Files:**
- Create local-only images in `takehome-packaging/explainer/assets/keyframes/`

**Interfaces:**
- Consumes: approved cost estimates and `takehome-packaging/explainer/prompts/keyframes.md`
- Produces: seven approved 16:9 keyframes for animation.

- [ ] **Step 1: Generate Scene 1 keyframe**

Run:

```bash
higgsfield generate create gpt_image_2 \
  --prompt "$(python3 - <<'PY'
from pathlib import Path
import re
text = Path('takehome-packaging/explainer/prompts/keyframes.md').read_text()
prompt = re.search(r'### Scene 1\\n\\n```text\\n(.+?)\\n```', text, re.S).group(1)
print(prompt)
PY
)" \
  --aspect_ratio 16:9 \
  --quality medium \
  --resolution 1k \
  --wait \
  --wait-timeout 20m \
  --wait-interval 5s
```

Expected: CLI prints a result URL or job ID for Scene 1.

- [ ] **Step 2: Repeat generation for Scenes 2-7**

Use the same command shape, changing `Scene 1` to `Scene 2`, then `Scene 3`, through `Scene 7`.

Expected: one result URL or job ID per scene.

- [ ] **Step 3: Download or save keyframe outputs**

For each result URL, save the image to:

```text
takehome-packaging/explainer/assets/keyframes/scene-01.png
takehome-packaging/explainer/assets/keyframes/scene-02.png
takehome-packaging/explainer/assets/keyframes/scene-03.png
takehome-packaging/explainer/assets/keyframes/scene-04.png
takehome-packaging/explainer/assets/keyframes/scene-05.png
takehome-packaging/explainer/assets/keyframes/scene-06.png
takehome-packaging/explainer/assets/keyframes/scene-07.png
```

If the CLI prints local paths instead of URLs, copy or rename the files to those exact paths.

- [ ] **Step 4: Build a keyframe contact sheet**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
imgs = sorted(Path('takehome-packaging/explainer/assets/keyframes').glob('scene-*.png'))
rows = []
for img in imgs:
    rows.append(f'<figure><img src="{img.name}" alt="{img.stem}"><figcaption>{img.stem}</figcaption></figure>')
html = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>vcbrief keyframes</title>
<style>body{font-family:system-ui,sans-serif;margin:24px;background:#f7f2e8;color:#211b16}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}img{width:100%;border:2px solid #211b16;border-radius:8px}figcaption{font-weight:700;margin-top:6px}</style></head><body>
<h1>vcbrief explainer keyframes</h1><div class="grid">''' + '\\n'.join(rows) + '</div></body></html>'
Path('takehome-packaging/explainer/assets/keyframes/contact-sheet.html').write_text(html)
print('takehome-packaging/explainer/assets/keyframes/contact-sheet.html')
PY
open takehome-packaging/explainer/assets/keyframes/contact-sheet.html
```

Expected: browser opens the contact sheet.

- [ ] **Step 5: Stop for keyframe review**

Send the user:

```text
Keyframes are ready in takehome-packaging/explainer/assets/keyframes/contact-sheet.html. Please review before I animate them.
```

Expected: user approves all keyframes or requests specific regenerations.

---

### Task 5: Generate Motion Clips

**Files:**
- Create local-only videos in `takehome-packaging/explainer/assets/clips/`

**Interfaces:**
- Consumes: approved keyframes and `takehome-packaging/explainer/prompts/motion.md`
- Produces: seven approximately 9-second silent animated clips.

- [ ] **Step 1: Generate Scene 1 motion clip**

Run:

```bash
higgsfield generate create seedance_2_0 \
  --prompt "$(python3 - <<'PY'
from pathlib import Path
text = Path('takehome-packaging/explainer/prompts/motion.md').read_text()
line = [l for l in text.splitlines() if l.startswith('1. ')][0][3:]
print(line)
PY
)" \
  --image takehome-packaging/explainer/assets/keyframes/scene-01.png \
  --aspect_ratio 16:9 \
  --duration 9 \
  --resolution 720p \
  --genre comedy \
  --generate_audio false \
  --wait \
  --wait-timeout 30m \
  --wait-interval 5s
```

Expected: CLI prints a result URL or job ID for Scene 1 motion.

- [ ] **Step 2: Repeat for Scenes 2-7**

Use the same command shape, changing the motion prompt line and keyframe path:

```text
scene-02.png -> prompt line "2. "
scene-03.png -> prompt line "3. "
scene-04.png -> prompt line "4. "
scene-05.png -> prompt line "5. "
scene-06.png -> prompt line "6. "
scene-07.png -> prompt line "7. "
```

Expected: one result URL or job ID per scene.

- [ ] **Step 3: Download or save clips**

For each output, save to:

```text
takehome-packaging/explainer/assets/clips/scene-01.mp4
takehome-packaging/explainer/assets/clips/scene-02.mp4
takehome-packaging/explainer/assets/clips/scene-03.mp4
takehome-packaging/explainer/assets/clips/scene-04.mp4
takehome-packaging/explainer/assets/clips/scene-05.mp4
takehome-packaging/explainer/assets/clips/scene-06.mp4
takehome-packaging/explainer/assets/clips/scene-07.mp4
```

Expected: seven MP4 files exist.

- [ ] **Step 4: Verify clip count**

Run:

```bash
find takehome-packaging/explainer/assets/clips -maxdepth 1 -name 'scene-*.mp4' | sort | wc -l
```

Expected:

```text
       7
```

---

### Task 6: Generate Voiceover And Music

**Files:**
- Create local-only: `takehome-packaging/explainer/assets/audio/voiceover.mp3`
- Create local-only: `takehome-packaging/explainer/assets/audio/music-bed.mp3`

**Interfaces:**
- Consumes: approved script and audio prompts.
- Produces: audio tracks for local assembly.

- [ ] **Step 1: Generate narrator voiceover**

Run:

```bash
higgsfield generate create text2speech_v2 \
  --model seed_speech \
  --voice_id dc382508-c8bd-443c-8cb2-46e57b8d2e6f \
  --voice_type preset \
  --prompt "$(python3 - <<'PY'
from pathlib import Path
import re
text = Path('takehome-packaging/explainer/script.md').read_text()
lines = re.findall(r'^Voiceover: (.+)$', text, flags=re.MULTILINE)
print(' '.join(lines))
PY
)" \
  --wait \
  --wait-timeout 20m \
  --wait-interval 5s
```

Expected: CLI prints a result URL or job ID.

- [ ] **Step 2: Save narrator output**

Download or rename the result to:

```text
takehome-packaging/explainer/assets/audio/voiceover.mp3
```

If the output is WAV, save it as `voiceover.wav` and update later commands to use that path.

- [ ] **Step 3: Generate music bed**

Run:

```bash
higgsfield generate create sonilo_music \
  --duration 75 \
  --prompt "jaunty 1950s corporate training film instrumental bed, pizzicato strings, light woodwinds, brushed percussion, small brass stabs, warm mono vintage texture, upbeat but unobtrusive under narration, no vocals" \
  --wait \
  --wait-timeout 20m \
  --wait-interval 5s
```

Expected: CLI prints a result URL or job ID.

- [ ] **Step 4: Save music output**

Download or rename the result to:

```text
takehome-packaging/explainer/assets/audio/music-bed.mp3
```

If the output is WAV, save it as `music-bed.wav` and update later commands to use that path.

- [ ] **Step 5: Stop for audio review**

Run:

```bash
open takehome-packaging/explainer/assets/audio/voiceover.mp3
open takehome-packaging/explainer/assets/audio/music-bed.mp3
```

Expected: audio opens for review. Ask the user whether Sterling and the music bed are acceptable. If one fails, run one alternate generation attempt as described in the design spec.

---

### Task 7: Assemble The Final Video Locally

**Files:**
- Create local-only: `takehome-packaging/explainer/assets/clips/list.txt`
- Create local-only: `takehome-packaging/explainer/final/silent-cut.mp4`
- Create local-only: `takehome-packaging/explainer/final/vcbrief-explainer.mp4`

**Interfaces:**
- Consumes: seven motion clips, voiceover, and music.
- Produces: final compressed MP4.

- [ ] **Step 1: Confirm ffmpeg is available**

Run:

```bash
ffmpeg -version | sed -n '1p'
ffprobe -version | sed -n '1p'
```

Expected: both commands print version lines.

- [ ] **Step 2: Create clip concat list**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
clips = sorted(Path('takehome-packaging/explainer/assets/clips').glob('scene-*.mp4'))
Path('takehome-packaging/explainer/assets/clips/list.txt').write_text(
    ''.join(f"file '{p.resolve()}'\n" for p in clips)
)
print(len(clips))
PY
```

Expected:

```text
7
```

- [ ] **Step 3: Concatenate silent clips**

Run:

```bash
ffmpeg -y \
  -f concat \
  -safe 0 \
  -i takehome-packaging/explainer/assets/clips/list.txt \
  -c:v libx264 \
  -pix_fmt yuv420p \
  -movflags +faststart \
  takehome-packaging/explainer/final/silent-cut.mp4
```

Expected: `takehome-packaging/explainer/final/silent-cut.mp4` exists.

- [ ] **Step 4: Mix voiceover and music**

Run:

```bash
ffmpeg -y \
  -i takehome-packaging/explainer/final/silent-cut.mp4 \
  -i takehome-packaging/explainer/assets/audio/voiceover.mp3 \
  -i takehome-packaging/explainer/assets/audio/music-bed.mp3 \
  -filter_complex "[2:a]volume=0.18[music];[1:a]volume=1.0[voice];[voice][music]amix=inputs=2:duration=first:dropout_transition=0[a]" \
  -map 0:v \
  -map "[a]" \
  -c:v libx264 \
  -preset medium \
  -crf 24 \
  -c:a aac \
  -b:a 160k \
  -shortest \
  -movflags +faststart \
  takehome-packaging/explainer/final/vcbrief-explainer.mp4
```

Expected: final MP4 exists and has video/audio.

- [ ] **Step 5: Verify duration and file size**

Run:

```bash
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 takehome-packaging/explainer/final/vcbrief-explainer.mp4
ls -lh takehome-packaging/explainer/final/vcbrief-explainer.mp4
```

Expected: duration is between `60` and `75` seconds after final clip timing. Seven 9-second clips should produce about 63 seconds before trims. If duration is outside the target, stop and adjust clip duration or edit timing before publishing.

- [ ] **Step 6: Open final video**

Run:

```bash
open takehome-packaging/explainer/final/vcbrief-explainer.mp4
```

Expected: video opens. Review intelligibility, music level, final line, and Micro-Industries card.

---

### Task 8: Add The Explainer Page And Main-Page Pill

**Files:**
- Create: `site/explainer.html`
- Modify: `site/index.html`
- Optional create: `site/assets/vcbrief-explainer.mp4`
- Test: `tests/test_site_static.py`

**Interfaces:**
- Consumes: final MP4.
- Produces: public static explainer page and main-page pill.

- [ ] **Step 1: Decide video storage**

Run:

```bash
size_bytes=$(stat -f%z takehome-packaging/explainer/final/vcbrief-explainer.mp4)
echo "$size_bytes"
```

Expected: if size is under `40000000`, copy into `site/assets/`. If size is `40000000` or greater, stop and ask the user to choose a hosted video location before continuing; do not create `site/explainer.html` until the video source is known.

- [ ] **Step 2: Copy local MP4 if static storage is acceptable**

If size is under `40000000`, run:

```bash
mkdir -p site/assets
cp takehome-packaging/explainer/final/vcbrief-explainer.mp4 site/assets/vcbrief-explainer.mp4
```

Expected: `site/assets/vcbrief-explainer.mp4` exists.

- [ ] **Step 3: Create explainer page**

Create `site/explainer.html` with:

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Email Agent Explainer Video</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  :root{--blue:#146aff;--ink:#212b36;--muted:#60788c;--faint:#5e7184;--paper:#fafafa;--line:#e6e8eb}
  *{box-sizing:border-box}
  body{margin:0;background:var(--paper);color:var(--ink);font-family:'Public Sans',system-ui,sans-serif}
  .wrap{max-width:860px;margin:0 auto;padding:28px 20px 44px}
  .brand{font-size:13px;font-weight:700;color:var(--blue);letter-spacing:.02em}
  h1{font-size:28px;font-weight:700;margin:8px 0 8px}
  .sub{font-size:14px;color:var(--muted);line-height:1.5;margin:0 0 18px;max-width:66ch}
  .links{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0}
  .pill{display:inline-block;font-size:12.5px;font-weight:600;color:var(--blue);background:#eef4ff;border:1px solid #d7e5ff;border-radius:99px;padding:5px 12px;text-decoration:none}
  .pill:hover{background:#e2edff}
  .video{width:100%;aspect-ratio:16/9;background:#111;border:1px solid var(--line);border-radius:10px;display:block;box-shadow:0 1px 3px rgba(33,43,54,.08)}
  .note{font-size:12.5px;color:var(--faint);line-height:1.5;margin-top:14px}
  a:focus-visible,.pill:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
</style>
</head>
<body>
<main class="wrap">
  <div class="brand">vcbrief · email agent explainer</div>
  <h1>Email Agent Explainer Video</h1>
  <p class="sub">A vintage-style explanation of the PM reasoning behind vcbrief: the investor problem, the scoped V1, and the guardrails that make the email agent trustworthy.</p>
  <video class="video" src="assets/vcbrief-explainer.mp4" controls preload="metadata" poster=""></video>
  <p class="note">Rubberhose + instructional-film style. Synthetic, illustrative data only.</p>
  <div class="links">
    <a class="pill" href="/">Back to briefing</a>
    <a class="pill" href="https://prediction-trust-card.vercel.app" target="_blank" rel="noopener">Prediction Trust Card</a>
    <a class="pill" href="https://prediction-eval-harness.vercel.app" target="_blank" rel="noopener">Prediction Eval Harness</a>
  </div>
</main>
</body>
</html>
```

- [ ] **Step 4: Add the main-page pill**

In `site/index.html`, restore a single pill row below the `.sub` paragraph and above `.companions`:

```html
  <div class="links">
    <a class="pill" href="explainer.html">Email Agent Explainer Video</a>
  </div>
```

Also restore the pill CSS in the `<style>` block:

```css
  .links{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
  .pill{display:inline-block;font-size:12.5px;font-weight:600;color:var(--blue);
        background:#eef4ff;border:1px solid #d7e5ff;border-radius:99px;
        padding:5px 12px;text-decoration:none}
  .pill:hover{background:#e2edff}
```

- [ ] **Step 5: Add static site tests**

Create or update `tests/test_site_static.py` with:

```python
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_index_links_to_explainer_video_page():
    html = (ROOT / "site" / "index.html").read_text()
    assert "Email Agent Explainer Video" in html
    assert 'href="explainer.html"' in html
    assert "github.com" not in html
    assert "VIDEO_URL_PLACEHOLDER" not in html


def test_explainer_page_contains_video_and_companion_links():
    html = (ROOT / "site" / "explainer.html").read_text()
    assert "<title>Email Agent Explainer Video</title>" in html
    assert "assets/vcbrief-explainer.mp4" in html
    assert "https://prediction-trust-card.vercel.app" in html
    assert "https://prediction-eval-harness.vercel.app" in html
    assert "github.com" not in html
```

- [ ] **Step 6: Run static tests**

Run:

```bash
.venv/bin/python -m pytest tests/test_site_static.py -q
```

Expected: tests pass.

- [ ] **Step 7: Run full tests**

Run:

```bash
.venv/bin/python -m pytest -q
```

Expected: full suite passes.

- [ ] **Step 8: Commit site integration**

Run:

```bash
git add site/index.html site/explainer.html tests/test_site_static.py
if [ -f site/assets/vcbrief-explainer.mp4 ]; then git add site/assets/vcbrief-explainer.mp4; fi
git commit -m "feat(site): add email agent explainer video page"
```

Expected: commit succeeds.

---

### Task 9: Deploy And Verify `vcbrief.vercel.app/explainer.html`

**Files:**
- No file changes expected after Task 8.

**Interfaces:**
- Consumes: committed site integration.
- Produces: deployed explainer page.

- [ ] **Step 1: Deploy the site directory**

Run:

```bash
npx vercel@latest deploy /Users/seanwinslow/Code-Brain/crunchbase-prototype-playground/site --prod --yes --project vcbrief
```

Expected: CLI reports `Aliased https://vcbrief.vercel.app`.

- [ ] **Step 2: Verify explainer page response**

Run:

```bash
curl -L -I https://vcbrief.vercel.app/explainer.html
```

Expected: HTTP `200`.

- [ ] **Step 3: Verify main page pill and no GitHub link**

Run:

```bash
python3 - <<'PY'
from urllib.request import urlopen
index = urlopen('https://vcbrief.vercel.app', timeout=20).read().decode('utf-8', 'replace')
explainer = urlopen('https://vcbrief.vercel.app/explainer.html', timeout=20).read().decode('utf-8', 'replace')
assert 'Email Agent Explainer Video' in index
assert 'href="explainer.html"' in index
assert 'github.com' not in index
assert '<title>Email Agent Explainer Video</title>' in explainer
assert 'Prediction Trust Card' in explainer
assert 'Prediction Eval Harness' in explainer
assert 'github.com' not in explainer
print('explainer deployment verified')
PY
```

Expected:

```text
explainer deployment verified
```

- [ ] **Step 4: Manual browser verification**

Run:

```bash
open https://vcbrief.vercel.app
open https://vcbrief.vercel.app/explainer.html
```

Expected:

- Main page shows the `Email Agent Explainer Video` pill.
- Explainer page loads.
- Video plays with voiceover and music.
- Companion links work.

---

### Task 10: Final PR Update

**Files:**
- Reads git state.

**Interfaces:**
- Consumes: committed site/video changes.
- Produces: pushed branch and PR update or new PR, depending on current branch state.

- [ ] **Step 1: Check branch and status**

Run:

```bash
git status -sb
git branch --show-current
```

Expected: on a `codex/` branch with no unstaged non-ignored changes.

- [ ] **Step 2: Push branch**

Run:

```bash
git push
```

Expected: branch pushes to origin. If no upstream exists, run:

```bash
git push -u origin "$(git branch --show-current)"
```

- [ ] **Step 3: Update PR body**

Run:

```bash
gh pr view --json number,url,headRefName
```

Expected: PR exists for current branch. Add a comment with:

```text
Explainer video page added:
- https://vcbrief.vercel.app/explainer.html

Verification:
- .venv/bin/python -m pytest -q
- deployed explainer page returned HTTP 200
- video plays locally and on Vercel
```

Use:

```bash
gh pr comment --body-file /tmp/vcbrief-explainer-pr-comment.md
```

Expected: PR comment posts.
