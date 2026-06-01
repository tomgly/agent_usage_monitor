from __future__ import annotations

from datetime import datetime

from agent_usage_monitor.models.usage import ProviderUsage
from agent_usage_monitor.providers.base import BaseProvider


class CodexProvider(BaseProvider):
    name = "codex"

    def get_usage(self) -> ProviderUsage:
        return ProviderUsage(
            provider="codex",
            title="OpenAI Codex",
            limits=[],
            source="codex",
            updated_at=datetime.now(),
        )
