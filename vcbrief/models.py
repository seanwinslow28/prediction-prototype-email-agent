from __future__ import annotations
import datetime as dt
from typing import Literal
from pydantic import BaseModel, Field, NonNegativeInt

EMPLOYEE_BANDS = {
    "c_00001_00010", "c_00011_00050", "c_00051_00100", "c_00101_00250",
    "c_00251_00500", "c_00501_01000", "c_01001_05000", "c_05001_10000",
    "c_10001_max",
}
Direction = Literal["declining", "stable", "growing", "uncertain"]
Sentiment = Literal["positive", "neutral", "negative"]


class EntityIdentifier(BaseModel):
    uuid: str
    value: str
    permalink: str
    entity_def_id: str = "organization"


class FundingRound(BaseModel):
    uuid: str
    investment_type: str            # "Seed", "Series A", ...
    money_raised: NonNegativeInt    # USD
    announced_on: dt.date
    lead_investors: list[str] = Field(default_factory=list)


class NewsItem(BaseModel):
    uuid: str
    posted_on: dt.date
    title: str
    sentiment: Sentiment = "neutral"


class Organization(BaseModel):
    uuid: str
    permalink: str
    name: str
    short_description: str
    categories: list[str]
    num_employees_enum: str
    founded_on: dt.date
    funding_total: NonNegativeInt
    last_funding_type: str
    last_funding_at: dt.date
    num_funding_rounds: NonNegativeInt
    headcount: NonNegativeInt
    headcount_delta_pct: float          # 90-day, e.g. 0.18 == +18%
    hub_tags: list[str] = Field(default_factory=list)
    funding_rounds: list[FundingRound] = Field(default_factory=list)
    news: list[NewsItem] = Field(default_factory=list)
    # Crunchbase's own scores, kept for display parity (NOT our rubric output):
    cb_growth_score: int | None = None
    cb_heat_score: int | None = None
    updated_at: dt.date | None = None

    @property
    def identifier(self) -> EntityIdentifier:
        return EntityIdentifier(uuid=self.uuid, value=self.name, permalink=self.permalink)

    def model_post_init(self, _ctx) -> None:
        if self.num_employees_enum not in EMPLOYEE_BANDS:
            raise ValueError(
                f"num_employees_enum must be a known band, got {self.num_employees_enum!r}"
            )


class FactorContribution(BaseModel):
    name: str
    raw_value: float
    normalized: float       # 0-100
    weight: float
    contribution: float     # points added to the score
    evidence: str           # human-readable "why"


class MomentumScore(BaseModel):
    company_id: str
    score: int                          # 0-100
    factors: list[FactorContribution]
    confidence: Literal["low", "medium", "high"]
    missing_inputs: list[str] = Field(default_factory=list)


# --- Action + Calibration layer (docs/08-followup-action-calibration.md) ---
Action = Literal["double_down", "intervene", "source"]
Trust = Literal["reliable", "directional", "verify"]


class Prescription(BaseModel):
    """The 'so what' next to a flag: a recommended move and how much to trust it.

    Computed in plain Python (prescribe.py) — the LLM never authors it. The trust tier is
    evidence quality on synthetic data; in production it is the Eval Harness's per-segment
    hit-rate and the Trust Card's calibration state. The label is the seam.
    """
    action: Action
    action_label: str       # human label: "Double down" / "Intervene" / "Source"
    rationale: str          # one line, word-only (no invented numerals)
    trust: Trust
    trust_label: str        # "Reliable" / "Directional" / "Verify"
    trust_why: str          # why this calibration tier
