from __future__ import annotations

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from agent_usage_monitor.models.usage import UsageLimit


def format_reset(
    limit: UsageLimit,
    timezone_name: str | None = None,
    locale: str = "en",
) -> str:
    if limit.reset_kind == "weekly":
        return _format_weekly_reset(limit, timezone_name, locale)

    return _format_short_reset(limit, locale)


def _format_short_reset(limit: UsageLimit, locale: str) -> str:
    if limit.reset_at is None:
        return limit.reset_label or "-"

    now = datetime.now(timezone.utc)
    reset_at = _as_utc(limit.reset_at)
    seconds = int((reset_at - now).total_seconds())

    if seconds < 60:
        return "1分未満" if locale == "ja" else "less than 1 minute"

    minutes = seconds // 60
    hours = minutes // 60
    rest_minutes = minutes % 60

    if hours == 0:
        return f"{minutes}分後" if locale == "ja" else f"in {minutes} min"

    if rest_minutes == 0:
        return f"{hours}時間後" if locale == "ja" else f"in {hours}h"

    return (
        f"{hours}時間{rest_minutes}分後"
        if locale == "ja"
        else f"in {hours}h {rest_minutes}m"
    )


def _format_weekly_reset(
    limit: UsageLimit,
    timezone_name: str | None,
    locale: str,
) -> str:
    if limit.reset_at is None:
        return limit.reset_label or "-"

    local_time = _to_local_time(limit.reset_at, timezone_name)

    if locale == "ja":
        return f"{local_time.month}月{local_time.day}日 {local_time.hour}時"

    month = local_time.strftime("%b")
    return f"{month} {local_time.day} {local_time.hour:02d}:00"


def _to_local_time(value: datetime, timezone_name: str | None) -> datetime:
    utc_value = _as_utc(value)

    if timezone_name:
        return utc_value.astimezone(ZoneInfo(timezone_name))

    return utc_value.astimezone()


def _as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)

    return value.astimezone(timezone.utc)
