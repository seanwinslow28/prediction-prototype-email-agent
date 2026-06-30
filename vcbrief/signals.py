"""New-signal detection + exact dedupe. BUILD per docs/03-implementation-plan.md Task 6."""
from __future__ import annotations
from vcbrief.models import Organization
from vcbrief.snapshot import Snapshot


def detect_changes(prev: Snapshot | None, orgs: list[Organization]):
    """Return a Detection(signals=[...], is_baseline=bool). Dedupes against the snapshot."""
    raise NotImplementedError("Build per docs/03-implementation-plan.md Task 6")
