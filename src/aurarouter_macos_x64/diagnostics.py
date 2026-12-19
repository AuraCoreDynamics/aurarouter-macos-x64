"""Hardware diagnostics for the AuraRouter macOS x64 backend."""

from __future__ import annotations

import platform
from typing import Any

from .logging import get_logger

logger = get_logger("diagnostics")


def run_diagnostic() -> dict[str, Any]:
    """Check macOS hardware capabilities."""
    logger.info("Starting macOS diagnostics...")
    chip = platform.processor()
    is_apple_silicon = "arm" in chip.lower() or "apple" in chip.lower()
    if is_apple_silicon:
        logger.info("Apple Silicon detected (M-series).")
    else:
        logger.info("Intel-based Mac detected.")
    return {"chip": chip, "is_apple_silicon": is_apple_silicon}
