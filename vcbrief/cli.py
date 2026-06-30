"""argparse entrypoint. BUILD per docs/03-implementation-plan.md Task 11.

  python -m vcbrief.cli --config config.example.toml            # writes out/digest_preview.html
  python -m vcbrief.cli --config config.example.toml --send     # needs VCBRIEF_SMTP_* env + recipients
"""
from __future__ import annotations


def main(argv: list[str] | None = None) -> int:
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 11")


if __name__ == "__main__":
    raise SystemExit(main())
