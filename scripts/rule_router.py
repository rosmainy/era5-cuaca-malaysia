"""Path-based rule router that maps file paths to relevant rule files."""

import sys
import logging
from pathlib import Path
from typing import List

logger = logging.getLogger(__name__)

RULE_MAP = {
    "tests/": ["rules-core.md", "rules-testing.md"],
    "src/visualization/": ["rules-core.md", "rules-visualization.md"],
    "src/processing/": ["rules-core.md", "rules-processing.md"],
    "src/data_sources/": ["rules-core.md", "rules-data.md"],
    "src/utils/": ["rules-core.md"],
    "knowledge/": ["rules-core.md", "rules-vault.md"],
    "scripts/": ["rules-core.md"],
    "agent_comms/": ["rules-core.md", "rules-vault.md"],
}
RULES_DIR = "knowledge/30-engine/rules"
DEFAULT = ["rules-core.md"]


class RuleRouter:
    """Maps file paths to relevant rule files from knowledge/30-engine/rules/."""

    def __init__(self, rules_dir: str = RULES_DIR) -> None:
        """Initialize router with rules directory."""
        self.rules_dir = Path(rules_dir)

    def get_rule_files(self, file_path: str) -> List[str]:
        """Get rule file paths for given source file."""
        return self._match_path(file_path) or DEFAULT

    def get_rules(self, file_path: str) -> str:
        """Get concatenated markdown content of matching rules."""
        contents = []
        for rule_file in self.get_rule_files(file_path):
            rule_path = self.rules_dir / rule_file
            if rule_path.exists():
                try:
                    contents.append(rule_path.read_text(encoding="utf-8"))
                except Exception as e:
                    logger.warning(f"Failed to read {rule_path}: {e}")
            else:
                logger.warning(f"Rule file not found: {rule_path}")
        return "\n\n".join(contents)

    def _match_path(self, file_path: str) -> List[str]:
        """Find best matching prefix in RULE_MAP."""
        for prefix, rules in RULE_MAP.items():
            if file_path.startswith(prefix):
                return rules
        return []


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(RuleRouter().get_rules(sys.argv[1]))
    else:
        print("Usage: python scripts/rule_router.py <file_path>")