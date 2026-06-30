import pytest
from vcbrief.data.mock_source import MockSource
from vcbrief.data.crunchbase_source import CrunchbaseSource
from vcbrief.models import Organization


def test_mock_source_returns_typed_orgs():
    src = MockSource()
    orgs = src.organizations(["ninjaone", "ramp"])
    assert all(isinstance(o, Organization) for o in orgs)
    assert {o.permalink for o in orgs} == {"ninjaone", "ramp"}


def test_mock_source_universe_supports_competitor_derivation():
    src = MockSource()
    assert len(src.all_organizations()) >= 8  # portfolio + non-portfolio peers


def test_data_source_has_no_write_methods():
    # Read-only seam: the interface exposes reads only.
    from vcbrief.data.base import DataSource
    write_ish = [m for m in dir(DataSource) if any(
        w in m for w in ("write", "update", "delete", "create", "put", "post"))]
    assert write_ish == []


def test_crunchbase_source_is_a_documented_stub():
    src = CrunchbaseSource(api_key="x")
    with pytest.raises(NotImplementedError):
        src.organizations(["ninjaone"])
