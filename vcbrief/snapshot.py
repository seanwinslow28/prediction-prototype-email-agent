"""Run-state persistence for 'what's new'. BUILD per docs/03-implementation-plan.md Task 6."""
from __future__ import annotations
from pathlib import Path
from pydantic import BaseModel, Field
from vcbrief.models import Organization


class Snapshot(BaseModel):
    funding_round_ids: list[str] = Field(default_factory=list)
    news_ids: list[str] = Field(default_factory=list)
    delivered_signal_ids: list[str] = Field(default_factory=list)

    @classmethod
    def from_detection(cls, orgs: list[Organization], detection) -> "Snapshot":
        raise NotImplementedError("Build per docs/03-implementation-plan.md Task 6")

    @classmethod
    def load(cls, path: str | Path) -> "Snapshot | None":
        raise NotImplementedError("Build per docs/03-implementation-plan.md Task 6")

    def save(self, path: str | Path) -> None:
        raise NotImplementedError("Build per docs/03-implementation-plan.md Task 6")
