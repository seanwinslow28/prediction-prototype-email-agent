---
description: Render the vcbrief briefing to HTML and open it in the browser (no email — safe offline fallback)
argument-hint: "[--fresh]"
allowed-tools: Bash(bash bin/preview-briefing.sh), Bash(bash bin/preview-briefing.sh --fresh)
---

Render the VC intelligence briefing to an HTML preview and open it in the browser. No email is
sent and no SMTP credentials are needed, so this works even if wifi or SMTP is down.

Run exactly this (append `--fresh` only if the user passed it in `$ARGUMENTS`):

```
bash bin/preview-briefing.sh $ARGUMENTS
```

Then report in one line that the preview opened in the browser and the subject line it shows
(from the script's `Preview written:` output). On failure, show the exact error and the one thing
to fix. Be fast and quiet — do not run tests or inspect other files unless I ask.
