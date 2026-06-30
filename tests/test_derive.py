from vcbrief.data.mock_source import MockSource
from vcbrief.derive import competitors_for, markets_for

def test_markets_are_the_company_categories():
    src = MockSource(); ninja = src.organizations(["ninjaone"])[0]
    assert "Cyber Security" in markets_for(ninja)

def test_competitors_share_a_category_and_exclude_self():
    src = MockSource()
    ninja = src.organizations(["ninjaone"])[0]
    comps = competitors_for(ninja, src.all_organizations())
    assert ninja.permalink not in {c.permalink for c in comps}
    assert all(set(c.categories) & set(ninja.categories) for c in comps)
