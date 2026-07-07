# tests/test_run.py
import json
from pathlib import Path
from vcbrief.config import Config
from vcbrief.data.mock_source import MockSource
from vcbrief.email_send import SMTPConfig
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


def test_events_cut_by_cap_surface_next_run_not_swallowed(tmp_path):
    # The cap + dedupe trap: a signal cut by max_events must NOT be marked delivered/seen,
    # or it would vanish forever instead of surfacing once the next section fills up.
    cfg = Config(portfolio=["ninjaone"], recipients=["gp@cedarbridge.vc"],
                 momentum_threshold=0, max_events=1)
    snap = tmp_path / "snap.json"
    src = MockSource()

    r1 = run(cfg, source=src, llm_client=None, send=False, preview_dir=tmp_path, snapshot_path=snap)
    assert r1.digest.sections["new_events"] == []      # baseline: no events

    # Simulate 2 "new" signals (a funding round + a news item) by dropping their uuids
    # from the saved snapshot, so run 2 detects both as new.
    data = json.loads(snap.read_text())
    data["funding_round_ids"] = [u for u in data["funding_round_ids"] if u != "r-ninjaone-c"]
    data["news_ids"] = [u for u in data["news_ids"] if u != "n-ninjaone-1"]
    snap.write_text(json.dumps(data))

    r2 = run(cfg, source=src, llm_client=None, send=False, preview_dir=tmp_path, snapshot_path=snap)
    assert len(r2.digest.sections["new_events"]) == 1
    assert r2.digest.overflow["new_events"] == 1

    r3 = run(cfg, source=src, llm_client=None, send=False, preview_dir=tmp_path, snapshot_path=snap)
    assert len(r3.digest.sections["new_events"]) == 1   # the cut signal surfaces, not swallowed
    assert "new_events" not in r3.digest.overflow

    r4 = run(cfg, source=src, llm_client=None, send=False, preview_dir=tmp_path, snapshot_path=snap)
    assert r4.digest.sections["new_events"] == []       # nothing repeated


def test_send_path_composes_subject_from_fund(tmp_path, monkeypatch):
    # Style precedent: tests/test_cli.py::test_smtp_failure_halts_cleanly. Stays offline —
    # the transport is mocked, the three-gate send guard in email_send.py is untouched.
    captured = {}

    def _fake_send(self, **kw):
        captured.update(kw)
    monkeypatch.setattr("vcbrief.email_send._RealSMTP.send", _fake_send)

    cfg = Config(portfolio=["ninjaone", "ramp", "wiz"], recipients=["gp@cedarbridge.vc"],
                 momentum_threshold=0, fund="Cedarbridge")
    result = run(cfg, source=MockSource(), llm_client=None, send=True,
                 preview_dir=tmp_path, snapshot_path=tmp_path / "snap.json",
                 smtp=SMTPConfig(host="h", port=587, user="u", password="p", sender="f@x.co"))

    assert captured["subject"] == result.digest.subject
    assert captured["subject"].startswith("Cedarbridge briefing: ")
