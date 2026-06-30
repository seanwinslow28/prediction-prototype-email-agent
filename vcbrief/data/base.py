from __future__ import annotations
from abc import ABC, abstractmethod
from vcbrief.models import Organization


class DataSource(ABC):
    """Read-only access to Crunchbase-shaped data. No write methods — by design.

    Hard constraint (intent spec): the agent never writes to or mutates any data
    source. This interface enforces that structurally — it exposes reads only.
    """

    @abstractmethod
    def organizations(self, permalinks: list[str]) -> list[Organization]:
        """Return the organizations for the given permalinks (the watchlist)."""

    @abstractmethod
    def all_organizations(self) -> list[Organization]:
        """Return the full known universe (used to derive competitors/markets)."""
