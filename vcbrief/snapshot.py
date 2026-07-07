# vcbrief/snapshot.py
from __future__ import annotations
import json
from pathlib import Path
from pydantic import BaseModel, Field, ValidationError
from vcbrief.models import Organization


class SnapshotError(Exception):
    """Raised when the persisted snapshot exists but cannot be parsed. Per the intent
    spec stop-rule, corrupt/unreadable snapshot state must halt delivery cleanly rather
    than be silently treated as a first run (which would re-fire everything as new)."""


class Snapshot(BaseModel):
    funding_round_ids: list[str] = Field(default_factory=list)
    news_ids: list[str] = Field(default_factory=list)
    delivered_signal_ids: list[str] = Field(default_factory=list)

    @classmethod
    def from_detection(cls, orgs: list[Organization], detection,
                       cut_signal_ids: set[str] | frozenset[str] = frozenset()) -> "Snapshot":
        # Signals cut by a section cap must NOT be recorded as seen — the cap + dedupe trap:
        # if they were, they'd never surface again. Excluding their uuids here lets
        # detect_changes re-detect them next run instead of silently swallowing them.
        cut_uuids = {s.id.split(":", 1)[1] for s in detection.signals if s.id in cut_signal_ids}
        return cls(
            funding_round_ids=[r.uuid for o in orgs for r in o.funding_rounds if r.uuid not in cut_uuids],
            news_ids=[n.uuid for o in orgs for n in o.news if n.uuid not in cut_uuids],
            delivered_signal_ids=[s.id for s in detection.signals if s.id not in cut_signal_ids],
        )

    @classmethod
    def load(cls, path: str | Path) -> "Snapshot | None":
        p = Path(path)
        if not p.exists():
            return None
        try:
            return cls(**json.loads(p.read_text()))
        except (json.JSONDecodeError, ValidationError, OSError, UnicodeDecodeError) as e:
            raise SnapshotError(
                f"Snapshot at {p} is unreadable ({e}); halting to avoid false-new signals."
            ) from e

    def save(self, path: str | Path) -> None:
        Path(path).write_text(self.model_dump_json(indent=2))
