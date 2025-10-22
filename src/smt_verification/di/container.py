"""Minimal dependency-injection container for orchestration wiring."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any, Dict, TypeVar

from ..config import AppSettings

T = TypeVar("T")
Provider = Callable[["Container"], T]


@dataclass(slots=True)
class Container:
    """A lightweight service registry with lazy provider evaluation."""

    settings: AppSettings
    _providers: Dict[str, Provider[Any]] = field(default_factory=dict)

    def register(self, key: str, provider: Provider[Any]) -> None:
        """Register a provider that will be invoked when resolving a dependency."""

        self._providers[key] = provider

    def resolve(self, key: str) -> Any:
        """Resolve a dependency by invoking its provider or returning direct values."""

        if key == "settings":
            return self.settings
        provider = self._providers.get(key)
        if provider is None:
            msg = f"No provider registered for key '{key}'."
            raise KeyError(msg)
        return provider(self)

    def extend(self, **providers: Provider[Any]) -> None:
        """Bulk register providers via keyword arguments."""

        for key, provider in providers.items():
            self.register(key, provider)


def build_container(settings: AppSettings) -> Container:
    """Create a container pre-populated with the core application services."""

    container = Container(settings=settings)
    # Settings are always available under the "settings" key
    container.register("settings", lambda _: settings)
    return container
