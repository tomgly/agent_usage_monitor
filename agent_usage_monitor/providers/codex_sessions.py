from __future__ import annotations

from pathlib import Path
from typing import Any

from agent_usage_monitor.providers.codex_auth import get_codex_home


def fetch_codex_session_usage() -> dict[str, Any]:
    files = sorted(_session_files(), reverse=True)

    if not files:
        return {"source": "codex_sessions", "limits": []}

    return {
        "source": "codex_sessions",
        "limits": [],
    }


def _session_files() -> list[Path]:
    sessions_dir = get_codex_home() / "sessions"

    if not sessions_dir.exists():
        return []

    return list(sessions_dir.rglob("rollout-*.jsonl"))
