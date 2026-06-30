from __future__ import annotations
from vcbrief.data.base import DataSource
from vcbrief.models import Organization


class CrunchbaseSource(DataSource):
    """Real Crunchbase v4 client — the one-class swap. STUB: documents the
    integration so the mock reads as rigor, not avoidance.

    Real implementation notes (research brief section 3):
      * Base URL https://api.crunchbase.com/v4 ; auth header X-cb-user-key
        (read from env, never logged).
      * Rate limit ~200 calls/min — wrap calls in a token-bucket limiter + retry/backoff.
      * Cards (funding_rounds, press_references, ...) return max 100 items — paginate.
      * The momentum stack (growth_score, heat_score, *_delta_d90, predictions) lives
        in the paid Predictions & Insights package — gate behind a tier flag.
      * Data is periodic, not live — stamp generated_on/updated_at; surface staleness.
    Endpoints are GET-only; this class has no write methods (read-only seam preserved).
    """

    def __init__(self, api_key: str) -> None:
        self._api_key = api_key  # provided from env by the caller; never logged

    def organizations(self, permalinks: list[str]) -> list[Organization]:
        raise NotImplementedError("Real Crunchbase client not built — prototype uses MockSource.")

    def all_organizations(self) -> list[Organization]:
        raise NotImplementedError("Real Crunchbase client not built — prototype uses MockSource.")
