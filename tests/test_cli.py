from vcbrief.cli import main

_SMTP_KEYS = ("VCBRIEF_SMTP_HOST", "VCBRIEF_SMTP_PORT", "VCBRIEF_SMTP_USER",
              "VCBRIEF_SMTP_PASS", "VCBRIEF_SMTP_FROM")


def _write_cfg(tmp_path):
    p = tmp_path / "c.toml"
    p.write_text('portfolio = ["ninjaone"]\nrecipients = ["gp@cedarbridge.vc"]\n')
    return p


def test_preview_run_exits_zero(tmp_path, monkeypatch):
    for k in _SMTP_KEYS:
        monkeypatch.delenv(k, raising=False)
    rc = main(["--config", str(_write_cfg(tmp_path)),
               "--preview-dir", str(tmp_path), "--snapshot", str(tmp_path / "s.json")])
    assert rc == 0
    assert (tmp_path / "digest_preview.html").exists()


def test_send_without_creds_refuses_cleanly(tmp_path, monkeypatch, capsys):
    # --send with no SMTP env must halt cleanly (nonzero rc + message), never a traceback.
    for k in _SMTP_KEYS:
        monkeypatch.delenv(k, raising=False)
    rc = main(["--config", str(_write_cfg(tmp_path)), "--send",
               "--preview-dir", str(tmp_path), "--snapshot", str(tmp_path / "s.json")])
    assert rc == 4
    assert "refused" in capsys.readouterr().out.lower()
    assert (tmp_path / "digest_preview.html").exists()   # preview still written


def test_smtp_failure_halts_cleanly(tmp_path, monkeypatch, capsys):
    # A rejected SMTP send (e.g. wrong app password) must surface a clean message, not a traceback.
    import smtplib
    for k, v in zip(_SMTP_KEYS, ("smtp.x", "587", "u@x.co", "wrong-pass", "u@x.co")):
        monkeypatch.setenv(k, v)

    def _boom(self, **kw):
        raise smtplib.SMTPAuthenticationError(535, b"auth failed")
    monkeypatch.setattr("vcbrief.email_send._RealSMTP.send", _boom)

    rc = main(["--config", str(_write_cfg(tmp_path)), "--send",
               "--preview-dir", str(tmp_path), "--snapshot", str(tmp_path / "s.json")])
    assert rc == 5
    assert "smtp" in capsys.readouterr().out.lower()
    assert (tmp_path / "digest_preview.html").exists()   # preview still written
