from __future__ import annotations

from datetime import datetime

from agent_usage_monitor.models.usage import ProviderUsage, UsageLimit
from agent_usage_monitor.providers.base import BaseProvider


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
        return {
            "source": "codex",
            "limits": [],
        }

    def _to_limits(self, data: dict) -> list[UsageLimit]:
        limits = []

        for item in data.get("limits", []):
            used = item.get("used_percent")
            remaining = None if used is None else 100 - used

            limits.append(
                UsageLimit(
                    label=item["label"],
                    used_percent=used,
                    remaining_percent=remaining,
                    reset_at=item.get("reset_at"),
                    reset_label=item.get("reset_label"),
                    reset_timezone=item.get("reset_timezone"),
                    reset_kind=item["reset_kind"],
                )
            )

        return limits
