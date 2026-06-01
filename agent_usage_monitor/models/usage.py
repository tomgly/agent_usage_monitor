from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Literal


ProviderName = Literal["codex", "claude"]
ResetKind = Literal["short", "weekly"]

@dataclass(frozen=True)
class UsageLimit:
    label: str
    used_percent: int | None
    remaining_percent: int | None
    reset_at: datetime | None
    reset_label: str | None
    reset_timezone: str | None
    reset_kind: ResetKind


@dataclass(frozen=True)
class ProviderUsage:
    provider: ProviderName
    title: str
    limits: list[UsageLimit]
    source: str
    updated_at: datetime
