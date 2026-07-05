# vcbrief/cli.py
from __future__ import annotations
import argparse, os
from pathlib import Path
from smtplib import SMTPException
from vcbrief.config import load_config, ConfigError
from vcbrief.data.mock_source import MockSource
from vcbrief.email_send import SMTPConfig, SendRefused
from vcbrief.snapshot import SnapshotError
from vcbrief.run import run

_NARRATION_MODEL = "claude-sonnet-4-6"   # narration only; the rubric owns every number

class _AnthropicClient:
    """Thin wrapper exposing complete(prompt)->str for narrate(). Narration only."""
    def complete(self, prompt: str) -> str:
        import anthropic
        msg = anthropic.Anthropic().messages.create(
            model=_NARRATION_MODEL, max_tokens=700,
            messages=[{"role": "user", "content": prompt}])
        return "".join(b.text for b in msg.content if getattr(b, "type", "") == "text")

def _smtp_from_env() -> SMTPConfig | None:
    keys = ("VCBRIEF_SMTP_HOST", "VCBRIEF_SMTP_PORT", "VCBRIEF_SMTP_USER",
            "VCBRIEF_SMTP_PASS", "VCBRIEF_SMTP_FROM")
    vals = [os.environ.get(k) for k in keys]
    if not all(vals):
        return None
    return SMTPConfig(host=vals[0], port=int(vals[1]), user=vals[2], password=vals[3], sender=vals[4])

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="VC intelligence briefing agent")
    ap.add_argument("--config", required=True)
    ap.add_argument("--send", action="store_true", help="actually email (needs SMTP env + recipients)")
    ap.add_argument("--preview-dir", default="out")
    ap.add_argument("--snapshot", default="out/snapshot.json")
    args = ap.parse_args(argv)
    try:
        cfg = load_config(args.config)
    except ConfigError as e:
        print(f"Config error: {e}"); return 2
    Path(args.preview_dir).mkdir(parents=True, exist_ok=True)
    # LLM client is None unless an API key is present (narration falls back to the template).
    client = None
    try:
        import anthropic  # noqa: F401
        if os.environ.get("ANTHROPIC_API_KEY"):
            client = _AnthropicClient()
    except Exception:
        client = None
    try:
        result = run(cfg, source=MockSource(), llm_client=client, send=args.send,
                     preview_dir=Path(args.preview_dir), snapshot_path=Path(args.snapshot),
                     smtp=_smtp_from_env())
    except SnapshotError as e:
        # Spec stop-rule: corrupt/unreadable snapshot state halts delivery cleanly.
        print(f"Snapshot error: {e}"); return 3
    except SendRefused as e:
        # A send was requested but a gate (creds / recipients) is unmet — refuse cleanly.
        print(f"Send refused: {e}")
        print(f"(A preview was still written to {args.preview_dir}/digest_preview.html.)")
        return 4
    except SMTPException as e:
        # The SMTP server rejected the send (bad app password, TLS, connectivity) — clean message.
        print(f"Email send failed (SMTP): {e}")
        print("Check your VCBRIEF_SMTP_* settings / Gmail app password in .env. "
              f"A preview was still written to {args.preview_dir}/digest_preview.html.")
        return 5
    if args.send:
        print(f"Sent: '{result.digest.subject}' to {len(cfg.recipients)} recipient(s): "
              + ", ".join(str(r) for r in cfg.recipients))
    print(f"Preview written: {result.preview_path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
