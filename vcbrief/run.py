# vcbrief/run.py
from __future__ import annotations
from pathlib import Path
from pydantic import BaseModel
from vcbrief.config import Config
from vcbrief.data.base import DataSource
from vcbrief.momentum import score_company
from vcbrief.signals import detect_changes
from vcbrief.snapshot import Snapshot
from vcbrief.digest import assemble_digest, Digest
from vcbrief.narrate import narrate
from vcbrief.render import render_html
from vcbrief.email_send import EmailSender, SMTPConfig

class RunResult(BaseModel, arbitrary_types_allowed=True):
    digest: Digest
    preview_path: Path

def run(cfg: Config, *, source: DataSource, llm_client, send: bool,
        preview_dir: Path, snapshot_path: Path,
        smtp: SMTPConfig | None = None) -> RunResult:
    watch = [p for p in cfg.portfolio if p not in set(cfg.exclude)]
    orgs = source.organizations(watch)
    universe = source.all_organizations()
    scores = {o.permalink: score_company(o, universe) for o in orgs}
    prev = Snapshot.load(snapshot_path)
    detection = detect_changes(prev=prev, orgs=orgs)
    digest = assemble_digest(orgs=orgs, scores=scores, detection=detection,
                             universe=universe, threshold=cfg.momentum_threshold,
                             max_movers=cfg.max_movers, max_sourcing=cfg.max_sourcing,
                             max_events=cfg.max_events, fund=cfg.fund)
    lede = narrate(digest, client=llm_client)
    html = render_html(digest, lede)
    sender = EmailSender()
    preview = sender.deliver(html=html, subject=digest.subject,
                             recipients=[str(r) for r in cfg.recipients],
                             send=send, smtp=smtp, preview_dir=preview_dir)
    Snapshot.from_detection(orgs, detection, cut_signal_ids=set(digest.cut_signal_ids)).save(snapshot_path)
    return RunResult(digest=digest, preview_path=preview)
