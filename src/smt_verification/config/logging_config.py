"""Logging configuration utilities."""

from __future__ import annotations

import logging.config
from pathlib import Path
from typing import Mapping

import yaml


def configure_logging(config_path: Path) -> None:
    """Configure application logging from a YAML definition."""

    with config_path.open(encoding="utf-8") as handle:
        config_data = yaml.safe_load(handle) or {}
    if not isinstance(config_data, Mapping):
        msg = "Logging configuration must be a mapping compatible with dictConfig."
        raise ValueError(msg)
    logging.config.dictConfig(config_data)  # type: ignore[arg-type]
