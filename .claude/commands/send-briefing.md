---
description: Send the vcbrief VC intelligence briefing email to my inbox (live SMTP send)
argument-hint: "[--fresh]"
allowed-tools: Bash(bash bin/send-briefing.sh), Bash(bash bin/send-briefing.sh --fresh)
---

Send the VC intelligence briefing as a real email by running the project's send script.

Run exactly this (append `--fresh` only if the user passed it in `$ARGUMENTS`):

```
bash bin/send-briefing.sh $ARGUMENTS
```

Then report the outcome concisely:
- On success the script prints a line starting with `Sent:` — tell me the subject line and that it went to my inbox. One or two sentences, no walls of text.
- On failure (exit non-zero: `Send refused`, `Config error`, `Snapshot error`, an SMTP auth error, or a missing `.env`), show me the exact error line and the one thing to fix. Do NOT retry automatically and do NOT print my SMTP password.

This is a live send during a demo — be fast and quiet. Do not run tests, inspect other files, or do anything beyond running the script and relaying its result unless I ask.
