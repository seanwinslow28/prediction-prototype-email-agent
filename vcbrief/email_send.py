"""EmailSender: preview default + three-gate send guard. BUILD per Task 10.

A real send requires ALL THREE: send=True, present SMTP creds, and a non-empty recipient
list — otherwise SendRefused. Default delivery writes an HTML preview file.
"""
from __future__ import annotations
from pathlib import Path
from pydantic import BaseModel


class SendRefused(Exception):
    """Raised when a send is attempted without all gates satisfied. Never silently drops."""


class SMTPConfig(BaseModel):
    host: str
    port: int
    user: str
    password: str    # provided from env; never logged
    sender: str


class EmailSender:
    def __init__(self, transport=None) -> None:
        self.transport = transport

    def deliver(self, *, html: str, subject: str, recipients: list[str],
                send: bool, smtp: "SMTPConfig | None", preview_dir: Path) -> Path:
        raise NotImplementedError("Build per docs/03-implementation-plan.md Task 10")
