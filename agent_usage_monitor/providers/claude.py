from __future__ import annotations

import subprocess
from datetime import datetime

from agent_usage_monitor.models.usage import ProviderUsage
from agent_usage_monitor.providers.base import BaseProvider
from agent_usage_monitor.providers.claude_parser import parse_claude_usage


class ClaudeProvider(BaseProvider):
    name = "claude"

    def get_usage(self) -> ProviderUsage:
        output = self._run_claude_usage()

        return ProviderUsage(
            provider="claude",
            title="Claude Code",
            limits=parse_claude_usage(output),
            source="claude /usage",
            updated_at=datetime.now(),
        )

    def _run_claude_usage(self) -> str:
        result = subprocess.run(
            ["claude", "/usage"],
            capture_output=True,
            text=True,
            check=True,
            timeout=15,
        )

        return result.stdout
