"""High-level orchestration for the SMT first-article verification workflow."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence

from .comparison import ComparisonContext, ComparisonResult, Comparator
from .config import AppSettings
from .data_ingestion import DataIngestionContext, DataIngestionResult, DataSource
from .di import Container, build_container
from .image_processing import (
    ImageProcessingContext,
    ImageProcessingResult,
    ImageProcessor,
)
from .reporting import ReportContext, ReportGenerator, ReportPayload


@dataclass(slots=True)
class VerificationPipeline:
    """Co-ordinates ingestion, processing, comparison, and reporting stages."""

    settings: AppSettings
    data_source: DataSource
    comparator: Comparator
    image_processors: Sequence[ImageProcessor] = field(default_factory=tuple)
    reporters: Sequence[ReportGenerator] = field(default_factory=tuple)
    container: Container | None = None

    def _ensure_container(self) -> Container:
        if self.container is None:
            self.container = build_container(self.settings)
        return self.container

    def ingest(self) -> DataIngestionResult:
        """Retrieve artefacts required for verification."""

        context = DataIngestionContext(
            settings=self.settings,
            source_name=self.data_source.name,
        )
        return self.data_source.ingest(context)

    def process_images(
        self,
        ingestion_result: DataIngestionResult,
    ) -> ImageProcessingResult | None:
        """Execute the configured image processors sequentially."""

        if not self.image_processors:
            return None
        context = ImageProcessingContext(settings=self.settings)
        sources = tuple(
            asset
            for asset in (
                ingestion_result.production_records,
                ingestion_result.reference_design,
            )
            if asset is not None
        )
        if not sources:
            return None

        result: ImageProcessingResult | None = None
        for processor in self.image_processors:
            processor.warmup(context)
            result = processor.run(sources, context)
            processor.teardown(context)
        return result

    def compare(
        self,
        ingestion_result: DataIngestionResult,
        _: ImageProcessingResult | None = None,
    ) -> ComparisonResult:
        """Run the comparison strategy using ingested assets."""

        comparison_context = ComparisonContext(settings=self.settings)
        return self.comparator.compare(
            comparison_context,
            reference=ingestion_result.reference_design,
            candidate=ingestion_result.production_records,
        )

    def report(self, comparison_result: ComparisonResult) -> Sequence[ReportPayload]:
        """Invoke configured reporters to publish comparison outcomes."""

        if not self.reporters:
            return ()
        report_context = ReportContext(
            settings=self.settings,
            delivery_targets=self.settings.reporting.delivery_targets,
        )
        payloads: list[ReportPayload] = []
        for reporter in self.reporters:
            payloads.extend(reporter.generate(report_context, comparison_result))
        return tuple(payloads)

    def run(self) -> Sequence[ReportPayload]:
        """Execute the end-to-end verification workflow."""

        self._ensure_container()
        ingestion_result = self.ingest()
        processed = self.process_images(ingestion_result)
        comparison_result = self.compare(ingestion_result, processed)
        return self.report(comparison_result)
