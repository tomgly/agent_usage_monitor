from __future__ import annotations

from datetime import datetime

from agent_usage_monitor.models.usage import ProviderUsage, UsageLimit
from agent_usage_monitor.providers.base import BaseProvider
from agent_usage_monitor.providers.codex_api import fetch_codex_usage
from agent_usage_monitor.providers.codex_sessions import fetch_codex_session_usage


class CodexProvider(BaseProvider):
    name = "codex"

    def get_usage(self) -> ProviderUsage:
        data = self._fetch_usage()

        return ProviderUsage(
            provider="codex",
            title="OpenAI Codex",
            limits=self._to_limits(data),
            source=data.get("source", "codex"),
            updated_at=datetime.now(),
        )

    def _fetch_usage(self) -> dict:
        try:
            data = fetch_codex_usage()
            if data.get("limits"):
                return data
        except Exception:
            pass

        return fetch_codex_session_usage()

    def _to_limits(self, data: dict) -> list[UsageLimit]:
        return [
            UsageLimit(
                label=item["label"],
                used_percent=item["used_percent"],
                remaining_percent=100 - item["used_percent"],
                reset_at=item.get("reset_at"),
                reset_label=item.get("reset_label"),
                reset_timezone=item.get("reset_timezone"),
                reset_kind=item["reset_kind"],
            )
            for item in data.get("limits", [])
        ]
