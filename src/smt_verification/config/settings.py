"""Application settings and configuration loading utilities."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import yaml
from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class DataIngestionSettings(BaseModel):
    """Configuration block describing how production and reference data is sourced."""

    supported_formats: tuple[str, ...] = Field(
        default=("csv", "xlsx", "json"),
        description=(
            "Ordered preference of file formats supported by ingestion pipelines."
        ),
    )
    watch_directories: tuple[Path, ...] = Field(
        default=(),
        description="Optional directories watched for drop-folder ingestion workflows.",
    )
    metadata_schema_path: Path | None = Field(
        default=None,
        description="Optional schema file validating BOM or placement metadata.",
    )


class ImageProcessingSettings(BaseModel):
    """Configuration for image pre-processing, analysis, and feature extraction."""

    supported_formats: tuple[str, ...] = Field(
        default=("png", "jpeg", "tiff"),
        description="Image formats accepted by the processing pipeline.",
    )
    default_resolution_dpi: int = Field(
        default=600,
        ge=72,
        description="Baseline resolution the system targets when standardising imagery.",
    )
    preprocessing_pipeline: tuple[str, ...] = Field(
        default=("normalize", "align"),
        description="Identifiers for pre-processing steps executed in order.",
    )


class ComparisonSettings(BaseModel):
    """Configuration describing how reference and production artefacts are compared."""

    strategy: str = Field(
        default="structural",
        description="Identifier for the default comparison strategy implementation.",
    )
    tolerance: float = Field(
        default=0.01,
        ge=0.0,
        description="Global numeric tolerance applied when evaluating deviations.",
    )
    thresholds: Dict[str, float] = Field(
        default_factory=lambda: {
            "fiducial_alignment": 0.002,
            "component_presence": 0.0,
        },
        description="Fine-grained thresholds keyed by validation category.",
    )


class ReportingSettings(BaseModel):
    """Configuration that governs report generation and distribution."""

    output_formats: tuple[str, ...] = Field(
        default=("pdf", "html"),
        description="Formats produced for stakeholder consumption.",
    )
    template_directory: Path = Field(
        default=Path("templates"),
        description="Filesystem location of templating assets.",
    )
    delivery_targets: tuple[str, ...] = Field(
        default=(),
        description="Identifiers describing downstream delivery targets (email, mes, etc.).",
    )


class AppSettings(BaseSettings):
    """Strongly typed application configuration for the verification tool."""

    model_config = SettingsConfigDict(
        env_prefix="SMT_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    environment: str = Field(
        default="development",
        description="Deployment environment identifier (development/staging/production).",
    )
    data_root: Path = Field(
        default=Path("data"),
        description="Root directory where ingested artefacts are staged.",
    )
    logging_config_path: Path = Field(
        default=Path("config/logging.yaml"),
        description="Path to YAML-based logging configuration.",
    )
    ingestion: DataIngestionSettings = Field(
        default_factory=DataIngestionSettings,
        description="Nested configuration for data ingestion components.",
    )
    image_processing: ImageProcessingSettings = Field(
        default_factory=ImageProcessingSettings,
        description="Configuration values applied across image processing pipelines.",
    )
    comparison: ComparisonSettings = Field(
        default_factory=ComparisonSettings,
        description="Configuration options for comparison strategies.",
    )
    reporting: ReportingSettings = Field(
        default_factory=ReportingSettings,
        description="Configuration that controls report generation and delivery.",
    )

    @classmethod
    def from_yaml(cls, path: Path) -> "AppSettings":
        """Instantiate settings from a YAML file in addition to environment sources."""

        raw_settings = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if not isinstance(raw_settings, dict):
            msg = "Configuration file must contain a mapping at the root level."
            raise ValueError(msg)
        return cls(**raw_settings)


def load_settings(config_path: Path | None = None, **overrides: Any) -> AppSettings:
    """Load :class:`AppSettings` optionally merging YAML configuration and overrides."""

    data: Dict[str, Any] = {}
    if config_path is not None:
        data.update(AppSettings.from_yaml(config_path).model_dump(mode="python"))
    if overrides:
        data.update(overrides)
    return AppSettings(**data)
