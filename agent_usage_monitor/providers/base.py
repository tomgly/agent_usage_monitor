from __future__ import annotations

from abc import ABC, abstractmethod

from agent_usage_monitor.models.usage import ProviderUsage


class BaseProvider(ABC):
    """Base class for all usage providers."""

    name: str

    @abstractmethod
    def get_usage(self) -> ProviderUsage:
        """Return normalized usage data."""
        raise NotImplementedError
