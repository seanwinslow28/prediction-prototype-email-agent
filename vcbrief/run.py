"""Orchestrator pipeline. BUILD per docs/03-implementation-plan.md Task 11."""
from __future__ import annotations
from pathlib import Path
from vcbrief.config import load_config  # noqa: F401  (used by the built pipeline)


def run(cfg, *, source, llm_client, send: bool, preview_dir: Path,
        snapshot_path: Path, smtp=None):
    """config -> read -> derive -> score -> detect -> assemble -> narrate -> render -> deliver."""
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 11")
