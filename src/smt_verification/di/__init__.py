"""Dependency injection utilities for the SMT verification tool."""

from __future__ import annotations

from .container import Container, build_container

__all__ = ["Container", "build_container"]
