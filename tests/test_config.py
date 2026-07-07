import pytest
from vcbrief.config import load_config, Config, ConfigError

GOOD = """
portfolio = ["acme", "globex"]
recipients = ["gp@cedarbridge.vc", "analyst@cedarbridge.vc"]
exclude = []
momentum_threshold = 60
"""

def test_loads_valid_config(tmp_path):
    p = tmp_path / "c.toml"; p.write_text(GOOD)
    cfg = load_config(p)
    assert isinstance(cfg, Config)
    assert cfg.portfolio == ["acme", "globex"]
    assert cfg.recipients == ["gp@cedarbridge.vc", "analyst@cedarbridge.vc"]
    assert cfg.momentum_threshold == 60

def test_empty_portfolio_is_rejected(tmp_path):
    p = tmp_path / "c.toml"; p.write_text('portfolio = []\nrecipients = ["a@b.co"]\n')
    with pytest.raises(ConfigError):
        load_config(p)

def test_empty_recipients_is_rejected(tmp_path):
    p = tmp_path / "c.toml"; p.write_text('portfolio = ["acme"]\nrecipients = []\n')
    with pytest.raises(ConfigError):
        load_config(p)

def test_bad_email_is_rejected(tmp_path):
    p = tmp_path / "c.toml"; p.write_text('portfolio = ["acme"]\nrecipients = ["not-an-email"]\n')
    with pytest.raises(ConfigError):
        load_config(p)

def test_max_movers_zero_is_rejected(tmp_path):
    p = tmp_path / "c.toml"
    p.write_text('portfolio = ["acme"]\nrecipients = ["a@b.co"]\nmax_movers = 0\n')
    with pytest.raises(ConfigError):
        load_config(p)

def test_non_utf8_file_is_rejected_cleanly(tmp_path):
    # An undecodable file is "config invalid" -> ConfigError, never a raw traceback.
    p = tmp_path / "c.toml"; p.write_bytes(b"\xff\xfeportfolio")
    with pytest.raises(ConfigError):
        load_config(p)

def test_fund_defaults_to_your_fund(tmp_path):
    p = tmp_path / "c.toml"; p.write_text(GOOD)
    cfg = load_config(p)
    assert cfg.fund == "Your fund"

def test_empty_fund_is_rejected(tmp_path):
    p = tmp_path / "c.toml"
    p.write_text('portfolio = ["acme"]\nrecipients = ["a@b.co"]\nfund = ""\n')
    with pytest.raises(ConfigError):
        load_config(p)
