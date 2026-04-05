"""PreToolUse hook that intercepts high-risk tool executions via YOLO classification."""

import sys
import logging
from pathlib import Path
from typing import Optional

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.yolo_classifier import classify_command, RiskLevel

logger = logging.getLogger(__name__)

# Risk levels that are allowed without manual approval
ALLOWED_LEVELS = {RiskLevel.LOW, RiskLevel.MEDIUM}


def pre_tool_execution(command: str) -> bool:
    """Check if a tool/command is safe to execute based on YOLO risk classification.

    Args:
        command: The command string to evaluate.

    Returns:
        True if command is LOW or MEDIUM risk (safe to execute).
        False if command is HIGH risk (blocked).
    """
    risk = classify_command(command)

    if risk in ALLOWED_LEVELS:
        logger.info(f"[YOLO] {risk.value} Risk Approved: {command}")
        return True

    logger.warning(f"[YOLO] HIGH RISK Command Intercepted: {command}")
    return False


def pre_tool_execution_with_reason(command: str) -> tuple[bool, RiskLevel]:
    """Check risk level and return both decision and level.

    Args:
        command: The command string to evaluate.

    Returns:
        Tuple of (allowed: bool, risk_level: RiskLevel).
    """
    risk = classify_command(command)

    if risk in ALLOWED_LEVELS:
        logger.info(f"[YOLO] {risk.value} Risk Approved: {command}")
        return True, risk

    logger.warning(f"[YOLO] HIGH RISK Command Intercepted: {command}")
    return False, risk


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python scripts/pre_tool_hook.py <command>")
        sys.exit(1)

    command = " ".join(sys.argv[1:])
    allowed = pre_tool_execution(command)
    sys.exit(0 if allowed else 1)