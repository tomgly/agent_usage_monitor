from __future__ import annotations

import math
from datetime import datetime, timezone
from typing import Any

import requests

from agent_usage_monitor.providers.codex_auth import load_codex_auth

API_URL = "https://chatgpt.com/backend-api/wham/usage"


def fetch_codex_usage() -> dict[str, Any]:
    headers = _headers()
    if headers is None:
        return {"source": "codex_api", "limits": [], "error": "No Codex token"}

    response = requests.get(API_URL, headers=headers, timeout=10)
    response.raise_for_status()

    payload = response.json()
    data = payload.get("rate_limits") if isinstance(payload.get("rate_limits"), dict) else payload

    return {
        "source": "codex_api",
        "limits": parse_codex_usage(data),
    }


def parse_codex_usage(data: dict[str, Any]) -> list[dict[str, Any]]:
    rate_limit = data.get("rate_limit")

    if isinstance(rate_limit, dict):
        windows = [
            ("5-hour", rate_limit.get("primary_window")),
            ("weekly", rate_limit.get("secondary_window")),
        ]
    else:
        windows = [
            ("5-hour", data.get("primary")),
            ("weekly", data.get("secondary")),
        ]

    limits = []

    for label, window in windows:
        if not isinstance(window, dict):
            continue

        used = _used_percent(window)
        reset_at = _reset_at(window)

        if used is None:
            continue

        limits.append(
            {
                "label": label,
                "used_percent": used,
                "reset_at": reset_at,
                "reset_label": None,
                "reset_timezone": None,
                "reset_kind": "weekly" if label == "weekly" else "short",
            }
        )

    return limits


def _headers() -> dict[str, str] | None:
    auth = load_codex_auth()
    tokens = auth.get("tokens") if isinstance(auth.get("tokens"), dict) else {}
    token = tokens.get("access_token")

    if not token:
        return None

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "User-Agent": "codex_cli_rs/0.0.0",
        "originator": "codex_cli_rs",
        "Origin": "https://chatgpt.com",
        "Referer": "https://chatgpt.com/",
    }

    account_id = tokens.get("account_id")
    if account_id:
        headers["ChatGPT-Account-Id"] = account_id

    return headers


def _used_percent(window: dict[str, Any]) -> int | None:
    value = window.get("used_percent")

    if value is None or isinstance(value, bool):
        return None

    try:
        percent = float(value)
    except (TypeError, ValueError):
        return None

    if not math.isfinite(percent):
        return None

    return round(percent)


def _reset_at(window: dict[str, Any]) -> datetime | None:
    value = window.get("resets_at", window.get("reset_at"))

    if value is None:
        return None

    try:
        timestamp = float(value)
    except (TypeError, ValueError):
        return None

    if timestamp > 1e12:
        timestamp /= 1000

    try:
        return datetime.fromtimestamp(timestamp, tz=timezone.utc)
    except (OSError, OverflowError, ValueError):
        return None
