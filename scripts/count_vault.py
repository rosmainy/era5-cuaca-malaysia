#!/usr/bin/env python3
"""
FalakTech Vault Counter v1.0
Single Source of Truth (SSoT) for counting knowledge files.
Requirement: Count only .md files in knowledge/ (excluding hidden folders).
"""

from pathlib import Path
import sys

def count_vault(vault_path: Path = Path("knowledge")) -> int:
    """Count .md files in the vault, excluding hidden directories.

    Args:
        vault_path: Path to the knowledge directory.

    Returns:
        int: Total number of .md files found.
    """
    if not vault_path.exists():
        print(f"Error: {vault_path} does not exist.")
        return 0

    count = 0
    # Recursive glob for .md files
    for md_file in vault_path.rglob("*.md"):
        # Exclude hidden folders (those starting with .)
        if any(part.startswith('.') for part in md_file.relative_to(vault_path).parts):
            continue
        count += 1
    
    return count

if __name__ == "__main__":
    total = count_vault()
    # Output only the number for easy consumption by other scripts
    print(total)
