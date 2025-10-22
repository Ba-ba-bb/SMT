"""Comparison strategy primitives."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Mapping, Sequence

from ..config import AppSettings


@dataclass(slots=True)
class ComparisonContext:
    """Context shared with comparison strategies."""

    settings: AppSettings
    batch_id: str | None = None


@dataclass(slots=True)
class Deviation:
    """Structured description of a detected deviation."""

    code: str
    message: str
    severity: str = "info"
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(slots=True)
class ComparisonResult:
    """Result envelope returned by comparison strategies."""

    is_pass: bool
    deviations: Sequence[Deviation] = field(default_factory=tuple)
    score: float | None = None
    metadata: Mapping[str, Any] = field(default_factory=dict)


class Comparator(ABC):
    """Base class for all comparison strategy implementations."""

    name: str = "unnamed-comparator"

    @abstractmethod
    def compare(
        self,
        context: ComparisonContext,
        reference: Any,
        candidate: Any,
    ) -> ComparisonResult:
        """Compare reference artefacts with candidate data and return a result."""
