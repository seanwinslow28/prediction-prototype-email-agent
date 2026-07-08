# Repository Guidelines

## Project Structure & Module Organization

`vcbrief/` contains the Python package for the VC intelligence briefing agent. Core flow lives in `cli.py`, `run.py`, `digest.py`, `render.py`, `narrate.py`, and `email_send.py`; domain models and deterministic scoring live in `models.py`, `momentum.py`, `signals.py`, `derive.py`, and `prescribe.py`. Data access is isolated under `vcbrief/data/`, with synthetic fixture data in `vcbrief/data/fixtures/portfolio.json`.

`tests/` mirrors package behavior with pytest modules named `test_*.py`. `templates/` holds the Jinja email template, `public/` and `site/` hold static preview artifacts, `bin/` contains demo scripts, and `docs/` records the spec, architecture, audit, and follow-up planning.

## Build, Test, and Development Commands

Use Python 3.11+.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest -q
python -m vcbrief.cli --config config.example.toml
bash bin/build-preview.sh
bash bin/preview-briefing.sh
```

`pytest -q` runs the offline suite. The CLI command writes `out/digest_preview.html`. `bin/build-preview.sh` regenerates `public/index.html` from the agent render. `bin/preview-briefing.sh` uses `config.local.toml` when present and falls back to `config.example.toml`.

## Coding Style & Naming Conventions

Follow the existing Python style: 4-space indentation, type hints, small pure functions, and Pydantic models for structured domain data. Keep constants uppercase, helpers private with a leading underscore, and tests named for behavior, for example `test_send_without_creds_refuses_cleanly`. No formatter or linter is configured in `pyproject.toml`; keep edits consistent with nearby code.

## Testing Guidelines

Tests must remain offline and deterministic. Inject or monkeypatch LLM, SMTP, filesystem, and data-source behavior instead of making network calls or requiring credentials. Add focused tests next to the behavior being changed, and run `pytest -q` before handing off.

## Commit & Pull Request Guidelines

Recent history uses Conventional Commit-style subjects such as `feat(render): ...`, `fix(review): ...`, `docs: ...`, `ci: ...`, and `chore: ...`. Keep subjects imperative and scoped when useful.

Pull requests should describe the user-visible change, list the verification run, link relevant docs or issues, and include screenshots or generated preview paths when HTML output changes.

## Security & Configuration Tips

Never commit `.env`, `config.local.toml`, SMTP credentials, or real customer data. This repo uses synthetic Crunchbase-shaped data by default. Real email sends must preserve the three-gate guard: explicit `--send`, SMTP environment variables, and a non-empty recipient list.
