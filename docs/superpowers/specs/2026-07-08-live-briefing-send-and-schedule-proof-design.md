# Live Briefing Send and Schedule Proof Design

## Context

The take-home prototype has two surfaces:

- `site/briefing.html`, the polished hosted artifact generated for the V1 wrapper.
- `bash bin/send-briefing.sh --fresh`, the live SMTP send path used for the Screen Studio demo.

The live send currently regenerates HTML from `templates/digest.html.j2`; it does not read
`site/briefing.html`. That is the right architecture because the email should prove the agent can
produce and send the briefing, not merely forward a static file. The visual mismatch comes from
local demo config drift: `config.local.toml` uses a higher threshold than the hosted demo, so the
showcase NinjaOne `Intervene / Verify` card can disappear.

The repo also has no concrete schedule artifact today. Scheduling is documented as deferred, but
for the video Sean needs a credible file he can point to that says the agent would run at 8 AM if
wired to real secrets.

## Goals

1. Make the live email demo match the current V1 briefing content while preserving the real agent
   generation path.
2. Keep local secrets and the real recipient out of git.
3. Add a visible, reviewable schedule proof showing an 8 AM weekday send path.
4. Keep the implementation small enough for a take-home and avoid building a second delivery
   system.

## Non-Goals

- Do not send `site/briefing.html` directly as a static file.
- Do not add a backend or Vercel Cron endpoint.
- Do not commit real SMTP credentials or Sean's private recipient address.
- Do not make the scheduled job block normal tests or deploys.

## Design

### Live Send

`bin/send-briefing.sh` remains the single command for the Screen Studio demo:

```bash
bash bin/send-briefing.sh --fresh
```

The script will continue to use `config.local.toml` by default. Sean's local, gitignored
`config.local.toml` should be updated to mirror the polished demo settings while keeping his real
recipient:

```toml
fund = "Cedarbridge"
portfolio = ["ninjaone", "ramp", "wiz", "anthropic", "deel"]
recipients = ["demo-recipient@example.com"] # local file uses Sean's real inbox; never commit it
exclude = []
momentum_threshold = 50
max_movers = 5
max_sourcing = 2
max_events = 8
```

This keeps the email generated from the current template and data pipeline, while making the
output line up with `site/briefing.html`.

### Schedule Proof

Add `.github/workflows/scheduled-briefing.yml` with two triggers:

- `workflow_dispatch`, so Sean can manually trigger it in GitHub Actions during recording.
- `schedule` with `cron: "0 12 * * 1-5"` and an explicit comment that this is 8:00 AM America/New
  York during daylight saving time.

The job should:

1. Check out the repo.
2. Set up Python 3.11.
3. Install the package.
4. Write a temporary CI config from non-secret values plus a recipient stored in
   `VCBRIEF_RECIPIENTS`.
5. Run `python -m vcbrief.cli --config config.ci.toml --send --snapshot out/scheduled-snapshot.json`.

SMTP values and recipients come from GitHub Secrets:

- `VCBRIEF_SMTP_HOST`
- `VCBRIEF_SMTP_PORT`
- `VCBRIEF_SMTP_USER`
- `VCBRIEF_SMTP_PASS`
- `VCBRIEF_SMTP_FROM`
- `VCBRIEF_RECIPIENTS`

The workflow exists as a proof artifact and a manual demo trigger. It should not be required for
Vercel deploys, local development, or the test suite.

## Error Handling

- If SMTP secrets are missing, the CLI already refuses cleanly with `Send refused`.
- If GitHub Secrets are missing, the workflow should fail visibly in Actions; that is acceptable
  because this path is manually configured infrastructure.
- The local demo command should use `--fresh` to remove prior snapshot state and show the full
  baseline briefing.

## Testing

- Run `.venv/bin/python -m pytest -q`.
- Run `bash bin/send-briefing.sh --fresh` only when Sean explicitly wants a live email.
- Inspect the workflow file for the 8 AM schedule comment and `workflow_dispatch` trigger.

## Demo Script Beat

In Screen Studio, Sean can say:

> "The live demo command sends the same generated briefing the hosted page shows. The schedule is
> the boring infrastructure: this workflow is set to 8 AM ET on weekdays, and for the recording I
> can trigger the same path manually."
