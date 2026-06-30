# tests/test_email_send.py
import pytest
from vcbrief.email_send import EmailSender, SendRefused, SMTPConfig

class FakeSMTP:
    def __init__(self): self.sent = []
    def send(self, *, host, port, user, password, sender, recipients, subject, html):
        self.sent.append(recipients)

def test_default_writes_preview_and_does_not_send(tmp_path):
    s = EmailSender(transport=FakeSMTP())
    path = s.deliver(html="<html>hi</html>", subject="s", recipients=["a@b.co"],
                     send=False, smtp=None, preview_dir=tmp_path)
    assert path.exists() and s.transport.sent == []

def test_send_without_creds_is_refused(tmp_path):
    s = EmailSender(transport=FakeSMTP())
    with pytest.raises(SendRefused):
        s.deliver(html="<html/>", subject="s", recipients=["a@b.co"],
                  send=True, smtp=None, preview_dir=tmp_path)
    assert (tmp_path / "digest_preview.html").exists()   # preview still written on refuse
    assert s.transport.sent == []                         # and nothing was sent

def test_send_with_empty_recipients_is_refused(tmp_path):
    s = EmailSender(transport=FakeSMTP())
    smtp = SMTPConfig(host="h", port=587, user="u", password="p", sender="f@b.co")
    with pytest.raises(SendRefused):
        s.deliver(html="<html/>", subject="s", recipients=[],
                  send=True, smtp=smtp, preview_dir=tmp_path)
    assert (tmp_path / "digest_preview.html").exists()   # preview still written on refuse
    assert s.transport.sent == []                         # and nothing was sent

def test_send_with_all_gates_present_sends(tmp_path):
    s = EmailSender(transport=FakeSMTP())
    smtp = SMTPConfig(host="h", port=587, user="u", password="p", sender="f@b.co")
    s.deliver(html="<html/>", subject="s", recipients=["a@b.co"],
              send=True, smtp=smtp, preview_dir=tmp_path)
    assert s.transport.sent == [["a@b.co"]]
