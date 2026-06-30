# vcbrief/email_send.py
from __future__ import annotations
import smtplib
from email.mime.text import MIMEText
from pathlib import Path
from pydantic import BaseModel

class SendRefused(Exception):
    """Raised when a send is attempted without all gates satisfied. Never silently drops."""

class SMTPConfig(BaseModel):
    host: str
    port: int
    user: str
    password: str          # read from env by the caller; never logged
    sender: str

class _RealSMTP:
    def send(self, *, host, port, user, password, sender, recipients, subject, html):
        msg = MIMEText(html, "html"); msg["Subject"] = subject
        msg["From"] = sender; msg["To"] = ", ".join(recipients)
        with smtplib.SMTP(host, port, timeout=20) as srv:
            srv.starttls(); srv.login(user, password)
            srv.sendmail(sender, recipients, msg.as_string())

class EmailSender:
    def __init__(self, transport=None) -> None:
        self.transport = transport or _RealSMTP()

    def deliver(self, *, html: str, subject: str, recipients: list[str],
                send: bool, smtp: SMTPConfig | None, preview_dir: Path) -> Path:
        preview = Path(preview_dir) / "digest_preview.html"
        preview.write_text(html)
        if not send:
            return preview
        if smtp is None:
            raise SendRefused("Send requested but no SMTP credentials are configured.")
        if not recipients:
            raise SendRefused("Send requested but the recipient list is empty.")
        self.transport.send(host=smtp.host, port=smtp.port, user=smtp.user,
                            password=smtp.password, sender=smtp.sender,
                            recipients=recipients, subject=subject, html=html)
        return preview
