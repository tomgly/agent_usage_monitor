from __future__ import annotations

import re
from typing import Literal

from agent_usage_monitor.models.usage import UsageLimit


_PERCENT_RE = re.compile(r"(?P<percent>\d+)%\s+used", re.IGNORECASE)
_RESET_RE = re.compile(
    r"Resets\s+(?P<reset>.+?)\s+\((?P<timezone>[^)]+)\)",
    re.IGNORECASE,
)


def parse_claude_usage(output: str) -> list[UsageLimit]:
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    limits: list[UsageLimit] = []

    current_label: str | None = None
    current_percent: int | None = None

    for line in lines:
        label = _parse_label(line)
        if label is not None:
            current_label = label
            current_percent = None
            continue

        percent_match = _PERCENT_RE.search(line)
        if percent_match and current_label is not None:
            current_percent = int(percent_match.group("percent"))
            continue

        reset_match = _RESET_RE.search(line)
        if reset_match and current_label is not None and current_percent is not None:
            limits.append(
                UsageLimit(
                  label=current_label,
                  used_percent=current_percent,
                  remaining_percent=100 - current_percent,
                  reset_at=None,
                  reset_label=reset_match.group("reset"),
                  reset_timezone=reset_match.group("timezone"),
                  reset_kind=_reset_kind_for_label(current_label),
                )
            )

            current_label = None
            current_percent = None

    return limits


def _parse_label(line: str) -> str | None:
    normalized = line.strip().lower()

    if normalized == "current session":
        return "Current session"

    if normalized == "current week (all models)":
        return "Current week"

    if normalized == "current week":
        return "Current week"

    return None


def _reset_kind_for_label(label: str) -> Literal["short", "weekly"]:
    if label == "Current week":
        return "weekly"

    return "short"
