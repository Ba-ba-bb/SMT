"""Top-level package for the SMT first-article verification tool."""

from __future__ import annotations

from importlib import metadata

from .config import AppSettings, configure_logging, load_settings

try:
    __version__ = metadata.version("smt-first-article")
except metadata.PackageNotFoundError:  # pragma: no cover - package not installed
    __version__ = "0.0.0"

__all__ = [
    "__version__",
    "AppSettings",
    "configure_logging",
    "load_settings",
]
