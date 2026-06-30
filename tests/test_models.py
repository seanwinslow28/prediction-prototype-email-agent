import datetime as dt
import pytest
from pydantic import ValidationError
from vcbrief.models import Organization, FundingRound, EntityIdentifier


def make_org(**kw):
    base = dict(
        uuid="u-acme", permalink="acme", name="Acme",
        short_description="Test co", categories=["AI Infrastructure"],
        num_employees_enum="c_00101_00250", founded_on=dt.date(2021, 1, 1),
        funding_total=40_000_000, last_funding_type="Series B",
        last_funding_at=dt.date(2026, 6, 1), num_funding_rounds=3,
        headcount=180, headcount_delta_pct=0.18, hub_tags=[],
        funding_rounds=[], news=[], updated_at=dt.date(2026, 6, 20),
    )
    base.update(kw)
    return Organization(**base)


def test_organization_constructs_and_is_typed():
    org = make_org()
    assert org.permalink == "acme"
    assert org.headcount_delta_pct == 0.18


def test_num_employees_enum_must_be_a_known_band():
    with pytest.raises(ValidationError):
        make_org(num_employees_enum="180 employees")  # raw number is rejected


def test_funding_round_amount_is_non_negative():
    with pytest.raises(ValidationError):
        FundingRound(uuid="r1", investment_type="Seed",
                     money_raised=-1, announced_on=dt.date(2025, 1, 1),
                     lead_investors=[])
