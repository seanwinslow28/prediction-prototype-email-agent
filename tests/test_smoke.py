"""Skeleton smoke test: the foundational layer (models + read-only data seam) is wired.
The logic modules are typed stubs that raise NotImplementedError until built per
docs/03-implementation-plan.md. This proves the frame imports and the fixture loads.
"""
from vcbrief.data.mock_source import MockSource
from vcbrief.data.base import DataSource
from vcbrief.models import Organization


def test_fixture_loads_twelve_typed_orgs():
    uni = MockSource().all_organizations()
    assert len(uni) == 12
    assert all(isinstance(o, Organization) for o in uni)


def test_watchlist_lookup_returns_requested_companies():
    orgs = MockSource().organizations(["ninjaone", "ramp", "wiz", "anthropic", "deel"])
    assert {o.permalink for o in orgs} == {"ninjaone", "ramp", "wiz", "anthropic", "deel"}


def test_data_source_is_read_only_by_design():
    write_ish = [m for m in dir(DataSource)
                 if any(w in m for w in ("write", "update", "delete", "create", "put", "post"))]
    assert write_ish == []
