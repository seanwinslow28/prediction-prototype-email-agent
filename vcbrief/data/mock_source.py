from __future__ import annotations
import json
from pathlib import Path
from vcbrief.data.base import DataSource
from vcbrief.models import Organization

_FIXTURE = Path(__file__).parent / "fixtures" / "portfolio.json"


class MockSource(DataSource):
    """Loads Crunchbase-shaped fixtures. The default delivery for the prototype."""

    def __init__(self, fixture_path: Path = _FIXTURE) -> None:
        raw = json.loads(Path(fixture_path).read_text())
        self._orgs = {o["permalink"]: Organization(**o) for o in raw["organizations"]}

    def organizations(self, permalinks: list[str]) -> list[Organization]:
        return [self._orgs[p] for p in permalinks if p in self._orgs]

    def all_organizations(self) -> list[Organization]:
        return list(self._orgs.values())
