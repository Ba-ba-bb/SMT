"""Abstract interfaces for image processing pipelines."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Mapping, Sequence

from ..config import AppSettings


@dataclass(slots=True)
class ImageProcessingContext:
    """Context made available to image processing stages."""

    settings: AppSettings
    batch_id: str | None = None
    working_directory: Path | None = None


@dataclass(slots=True)
class ImageProcessingResult:
    """Container for the outputs produced by an image processor."""

    processed_assets: Sequence[Path]
    metadata: Mapping[str, Any] = field(default_factory=dict)


class ImageProcessor(ABC):
    """Base class for concrete image processors."""

    @abstractmethod
    def run(
        self,
        sources: Sequence[Path],
        context: ImageProcessingContext,
    ) -> ImageProcessingResult:
        """Execute the processor and return processed artefacts."""

    def warmup(self, context: ImageProcessingContext) -> None:
        """Hook for initialising expensive resources ahead of batch execution."""

    def teardown(self, context: ImageProcessingContext) -> None:
        """Hook for releasing resources once processing is complete."""
