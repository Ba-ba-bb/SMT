"""Reporting interfaces and primitives."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Mapping, Sequence

from ..comparison import ComparisonResult
from ..config import AppSettings


@dataclass(slots=True)
class ReportContext:
    """Context shared with report generators."""

    settings: AppSettings
    delivery_targets: Sequence[str] = field(default_factory=tuple)


@dataclass(slots=True)
class ReportPayload:
    """Describes a generated report artefact."""

    path: Path
    format: str
    metadata: Mapping[str, str] = field(default_factory=dict)


class ReportGenerator(ABC):
    """Base class for report generation implementations."""

    name: str = "unnamed-report"

    @abstractmethod
    def generate(
        self,
        context: ReportContext,
        comparison_result: ComparisonResult,
    ) -> Sequence[ReportPayload]:
        """Produce one or more report artefacts from a comparison result."""
