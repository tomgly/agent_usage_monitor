from __future__ import annotations

from datetime import datetime
from typing import Any


def fetch_codex_usage(auth: dict[str, Any]) -> dict[str, Any]:
    raise NotImplementedError("Codex API fetch is not implemented yet.")


def parse_codex_usage(data: dict[str, Any]) -> list[dict[str, Any]]:
    items = data.get("limits", [])

    return [
        {
            "label": item["label"],
            "used_percent": _used_percent(item),
            "reset_at": item.get("reset_at"),
            "reset_label": item.get("reset_label"),
            "reset_timezone": item.get("reset_timezone"),
            "reset_kind": item.get("reset_kind", "short"),
        }
        for item in items
    ]


def _used_percent(item: dict[str, Any]) -> int | None:
    if "used_percent" in item:
        return item["used_percent"]

    if "remaining_percent" in item:
        return 100 - item["remaining_percent"]

    return None
