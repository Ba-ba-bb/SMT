"""Abstract interfaces for data ingestion pipelines."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping

from ..config import AppSettings


@dataclass(slots=True)
class DataIngestionContext:
    """Context passed to ingestion sources when collecting artefacts."""

    settings: AppSettings
    source_name: str


@dataclass(slots=True)
class DataIngestionResult:
    """Structured payload representing ingested artefacts and metadata."""

    reference_design: Path | None
    production_records: Path | None
    metadata: Mapping[str, Any] = field(default_factory=dict)


class DataSource(ABC):
    """Interface that all ingestion connectors must implement."""

    name: str = "unnamed-source"

    @abstractmethod
    def ingest(self, context: DataIngestionContext) -> DataIngestionResult:
        """Collect domain artefacts and return a structured ingestion result."""
