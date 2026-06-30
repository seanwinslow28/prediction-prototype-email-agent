# vcbrief/snapshot.py
from __future__ import annotations
import json
from pathlib import Path
from pydantic import BaseModel, Field
from vcbrief.models import Organization


class Snapshot(BaseModel):
    funding_round_ids: list[str] = Field(default_factory=list)
    news_ids: list[str] = Field(default_factory=list)
    delivered_signal_ids: list[str] = Field(default_factory=list)

    @classmethod
    def from_detection(cls, orgs: list[Organization], detection) -> "Snapshot":
        return cls(
            funding_round_ids=[r.uuid for o in orgs for r in o.funding_rounds],
            news_ids=[n.uuid for o in orgs for n in o.news],
            delivered_signal_ids=[s.id for s in detection.signals],
        )

    @classmethod
    def load(cls, path: str | Path) -> "Snapshot | None":
        p = Path(path)
        return cls(**json.loads(p.read_text())) if p.exists() else None

    def save(self, path: str | Path) -> None:
        Path(path).write_text(self.model_dump_json(indent=2))
