#!/usr/bin/env python3
"""
FalakTech YOLO Risk Classifier
Inspired by Claude Code's YOLO Mode (Risk-Based Autonomy).
Uses regex-based classification for $0 cost and high speed.
Reference: Session 47 — Claude Code architecture leak (Part 2).
"""

import re
import sys
import argparse
from enum import Enum
from dataclasses import dataclass
from typing import List, Optional

class RiskLevel(Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

@dataclass
class RiskPattern:
    level: RiskLevel
    patterns: List[str]
    description: str

# Risk Matrix Definitions based on Session 47 research
RISK_MATRIX = [
    RiskPattern(
        level=RiskLevel.HIGH,
        patterns=[
            r'\brm\b',            # remove
            r'\bwrite\b',         # writing files
            r'\breplace\b',       # replacing content
            r'\bdelete\b',        # delete operations
            r'\bcommit\b',        # git commit
            r'\bpush\b',          # git push
            r'\bchmod\b',         # permission changes
            r'\bchown\b',         # ownership changes
            r'\binstall\b',       # package installation
            r'\bpip\b.*\binstall\b', 
            r'\bsudo\b',          # elevated privileges
            r'>',                 # shell redirection (write)
            r'>>',                # shell redirection (append)
        ],
        description="Destructive or state-changing actions. Always require manual approval."
    ),
    RiskPattern(
        level=RiskLevel.MEDIUM,
        patterns=[
            r'\bpytest\b',        # running tests (can have side effects)
            r'\bpython\b.*\bdream\.py\b',  # vault consolidation
            r'\bpython\b.*\bpipeline_doctor\.py\b',
            r'\bruff\b.*\bfix\b', # auto-fixing lint issues
            r'\bgit\b.*\badd\b',  # staging changes
            r'\bmkdir\b',         # directory creation
            r'\btouch\b',         # file creation
        ],
        description="Execution or staging actions. May require conditional approval."
    ),
    RiskPattern(
        level=RiskLevel.LOW,
        patterns=[
            r'\bls\b',            # list files
            r'\bgrep\b',          # search
            r'\bcat\b',           # read file
            r'\bread\b',          # read operations
            r'\bstatus\b',        # git status
            r'\bdiff\b',          # git diff
            r'\bfind\b',          # search files
            r'\btype\b',          # check type
            r'\bwhich\b',         # locate command
            r'\bhelp\b',          # show help
            r'\bcheck\b',         # ruff check (read-only)
        ],
        description="Read-only or status actions. Safe for autonomous execution."
    )
]

def classify_command(command: str) -> RiskLevel:
    """Classify a shell command into a RiskLevel.
    
    Args:
        command: The shell command string to analyze.
        
    Returns:
        The detected RiskLevel (defaulting to HIGH if unsure for safety).
    """
    cmd_lower = command.lower()
    
    # Check HIGH risk first (Safety First)
    for rp in RISK_MATRIX:
        if rp.level == RiskLevel.HIGH:
            for pattern in rp.patterns:
                if re.search(pattern, cmd_lower):
                    return RiskLevel.HIGH
                    
    # Check MEDIUM risk
    for rp in RISK_MATRIX:
        if rp.level == RiskLevel.MEDIUM:
            for pattern in rp.patterns:
                if re.search(pattern, cmd_lower):
                    return RiskLevel.MEDIUM
                    
    # Check LOW risk
    for rp in RISK_MATRIX:
        if rp.level == RiskLevel.LOW:
            for pattern in rp.patterns:
                if re.search(pattern, cmd_lower):
                    return RiskLevel.LOW
                    
    # Default to HIGH for unknown commands (Security/Safety Default)
    return RiskLevel.HIGH

def main():
    parser = argparse.ArgumentParser(description="FalakTech YOLO Risk Classifier")
    parser.add_argument("command", nargs="*", help="The command to classify")
    parser.add_argument("--verbose", action="store_true", help="Show detailed matching information")
    
    args = parser.parse_args()
    
    if not args.command:
        print("Usage: python scripts/yolo_classifier.py <command>")
        sys.exit(1)
        
    full_command = " ".join(args.command)
    risk = classify_command(full_command)
    
    print(f"[RISK: {risk.value}]")
    
    if risk == RiskLevel.HIGH:
        print("Manual approval REQUIRED.")
        sys.exit(2)  # Exit code 2 for high risk
    elif risk == RiskLevel.MEDIUM:
        print("Conditional approval suggested.")
        sys.exit(1)  # Exit code 1 for medium risk
    else:
        print("Autonomous execution APPROVED.")
        sys.exit(0)  # Exit code 0 for low risk

if __name__ == "__main__":
    main()
