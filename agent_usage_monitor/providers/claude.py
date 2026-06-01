from __future__ import annotations

from datetime import datetime

from agent_usage_monitor.models.usage import ProviderUsage
from agent_usage_monitor.providers.base import BaseProvider


class ClaudeProvider(BaseProvider):
    name = "claude"

    def get_usage(self) -> ProviderUsage:
        return ProviderUsage(
            provider="claude",
            title="Claude Code",
            limits=[],
            source="claude /usage",
            updated_at=datetime.now(),
        )
