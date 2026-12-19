"""Logging helper for the AuraRouter macOS x64 backend."""

from __future__ import annotations

import logging

from aurarouter.backend_runtime import get_backend_logger


def get_logger(name: str | None = None) -> logging.Logger:
    """Return a logger prefixed with the AuraRouter backend macOS-x64 namespace."""
    suffix = f"MacOSX64.{name}" if name else "MacOSX64"
    return get_backend_logger(suffix)
