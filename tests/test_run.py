# tests/test_run.py
from pathlib import Path
from vcbrief.config import Config
from vcbrief.data.mock_source import MockSource
from vcbrief.run import run

def test_end_to_end_renders_a_preview_on_mock_data(tmp_path):
    cfg = Config(portfolio=["ninjaone", "ramp", "wiz"],
                 recipients=["gp@cedarbridge.vc"], momentum_threshold=0)
    result = run(cfg, source=MockSource(), llm_client=None, send=False,
                 preview_dir=tmp_path, snapshot_path=tmp_path / "snap.json")
    assert result.preview_path.exists()
    assert "<html" in result.preview_path.read_text().lower()
    assert (tmp_path / "snap.json").exists()           # snapshot persisted

def test_second_run_is_deduped(tmp_path):
    cfg = Config(portfolio=["ninjaone"], recipients=["gp@cedarbridge.vc"], momentum_threshold=0)
    snap = tmp_path / "snap.json"
    run(cfg, source=MockSource(), llm_client=None, send=False, preview_dir=tmp_path, snapshot_path=snap)
    r2 = run(cfg, source=MockSource(), llm_client=None, send=False, preview_dir=tmp_path, snapshot_path=snap)
    assert r2.digest.sections["new_events"] == []      # nothing new the second time
