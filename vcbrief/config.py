"""Config loading + validation. BUILD per docs/03-implementation-plan.md Task 2."""
from __future__ import annotations
import tomllib
from pathlib import Path
from pydantic import BaseModel, EmailStr, Field, ValidationError, field_validator


class ConfigError(Exception):
    """Raised for any invalid configuration — surfaced to the user, never a traceback."""


class Config(BaseModel):
    portfolio: list[str] = Field(min_length=1)        # company permalinks
    recipients: list[EmailStr] = Field(min_length=1)
    exclude: list[str] = Field(default_factory=list)
    fund: str = Field(default="Your fund", min_length=1)   # subject-line "2-second layer" prefix
    momentum_threshold: int = 60                      # 0-100 inclusion cutoff
    max_movers: int = Field(default=5, ge=1)           # per-section render caps (item 6: event flood)
    max_sourcing: int = Field(default=3, ge=1)
    max_events: int = Field(default=8, ge=1)

    @field_validator("momentum_threshold")
    @classmethod
    def _in_range(cls, v: int) -> int:
        if not 0 <= v <= 100:
            raise ValueError("momentum_threshold must be 0-100")
        return v

def load_config(path: str | Path) -> Config:
    try:
        data = tomllib.loads(Path(path).read_bytes().decode("utf-8"))
    except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError) as e:
        raise ConfigError(f"Could not read config {path}: {e}") from e
    try:
        return Config(**data)
    except ValidationError as e:
        raise ConfigError(f"Invalid config: {e}") from e
