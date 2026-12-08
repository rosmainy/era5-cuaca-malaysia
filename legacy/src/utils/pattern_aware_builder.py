"""
pattern_aware_builder.py — Demonstrates vault pattern reading

Uses vault_reader.py to read patterns from knowledge/30-engine/
Shows how Claude Code can be pattern-aware without MCP.

Since: Session 21 (Option 2 — vault_reader validation)
References: [[pattern-injection]], [[pipeline-v2-6]]
"""

import sys
from pathlib import Path
from typing import Dict, List, Any, Optional

# Add parent directory to path for imports when run as script
if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from src.utils.vault_reader import VaultReader


class PatternAwareBuilder:
    """Builder that reads patterns from Obsidian vault.

    This class demonstrates how Claude Code can access the knowledge vault
    directly via file I/O, bypassing MCP limitations (see [[lesson-58]]).
    It loads patterns from [[30-engine]] and applies them during code generation.

    Attributes:
        reader: VaultReader instance for accessing the knowledge vault
        patterns: Dictionary of loaded patterns keyed by pattern name
    """

    def __init__(self, vault_path: Optional[Path] = None):
        """Initialize pattern-aware builder.

        Args:
            vault_path: Optional custom path to vault. Defaults to knowledge/ in repo root.
        """
        self.reader = VaultReader() if vault_path is None else VaultReader(VAULT_PATH=vault_path)
        self.patterns = self._load_patterns()

    def _load_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Load all patterns from knowledge/30-engine/.

        Returns:
            Dictionary mapping pattern filename (stem, without .md) to pattern note data.
            Patterns with errors are excluded. Filename field normalized to stem.

        Reference: [[pattern-injection]] workflow step 3
        """
        pattern_files: List[str] = self.reader.list_notes("30-engine")

        patterns: Dict[str, Dict[str, Any]] = {}
        for filename in pattern_files:
            note: Dict[str, Any] = self.reader.read_note(f"30-engine/{filename}")
            if "error" not in note:
                # Normalize filename to stem (remove folder prefix)
                note["filename"] = filename
                patterns[filename] = note

        return patterns

    def get_pattern(self, pattern_name: str) -> Dict[str, Any]:
        """Get a specific pattern by name.

        Args:
            pattern_name: Pattern filename without .md extension

        Returns:
            Pattern note dictionary, or empty dict if not found

        Example:
            >>> builder = PatternAwareBuilder()
            >>> pipeline = builder.get_pattern("pipeline-v2-6")
            >>> print(pipeline["frontmatter"]["version"])
        """
        return self.patterns.get(pattern_name, {})

    def list_available_patterns(self) -> List[str]:
        """List all available pattern names.

        Returns:
            Sorted list of pattern filenames (without .md)

        Reference: [[pattern-injection]] step 3 — Claude Code reads pattern files
        """
        return sorted(self.patterns.keys())

    def search_patterns(self, query: str) -> List[str]:
        """Search patterns by keyword in content.

        Args:
            query: Search term (case-insensitive)

        Returns:
            List of matching pattern names (stems only, without folder prefix)

        Use case: Find relevant patterns for current coding task
        """
        results = self.reader.search_notes(query)
        # Filter to only patterns in 30-engine, and normalize to stem
        pattern_files = set(self.patterns.keys())
        normalized = []
        for r in results:
            # r may be "30-engine/pipeline-v2-6" or just "pipeline-v2-6"
            if r in pattern_files:
                normalized.append(r)
            else:
                # Try extracting stem if full path (handle both / and \)
                stem = Path(r).stem
                if stem in pattern_files:
                    normalized.append(stem)
        return sorted(set(normalized))

    def get_pattern_dependencies(self, pattern_name: str) -> List[str]:
        """Extract linked patterns (dependencies) from a pattern.

        Args:
            pattern_name: Pattern to analyze

        Returns:
            List of pattern names referenced via [[links]]

        Example:
            >>> builder = PatternAwareBuilder()
            >>> deps = builder.get_pattern_dependencies("pipeline-v2-6")
            >>> print(deps)  # ['claude-code-builder', 'gemini-cli-researcher']
        """
        pattern = self.get_pattern(pattern_name)
        links = pattern.get("links", [])

        # Filter to only patterns that we have loaded
        available = set(self.patterns.keys())
        return [link for link in links if link in available]

    def apply_pattern(self, pattern_name: str, context: Dict[str, Any]) -> str:
        """
        Apply a pattern to generate code or documentation.

        Pattern source: knowledge/30-engine/[[pattern_name]]
        Context: User-provided data for code generation

        Args:
            pattern_name: Name of pattern to apply
            context: Dictionary with variables like:
                - target_file: Where to write the code
                - function_name: Name of function/class to create
                - purpose: What the code should do
                - requirements: List of specific requirements

        Returns:
            Generated code string with pattern metadata and references

        Raises:
            ValueError: If pattern not found

        Reference: [[pattern-injection]] step 4 — Pattern-aware code output
        """
        pattern = self.get_pattern(pattern_name)

        if not pattern:
            available = ", ".join(self.list_available_patterns())
            raise ValueError(f"Pattern '{pattern_name}' not found. Available: {available}")

        # Extract pattern metadata
        body = pattern.get("body", "")
        links = pattern.get("links", [])
        frontmatter = pattern.get("frontmatter", {})
        pattern_version = frontmatter.get("version", "unknown")

        # Validate required context keys
        required = {"target_file", "function_name", "purpose"}
        missing = required - context.keys()
        if missing:
            raise ValueError(f"Missing required context keys: {missing}")

        # Generate code with pattern reference header
        code_lines = [
            f'"""',
            f'Generated using pattern: [[{pattern_name}]] (v{pattern_version})',
            f'Source: knowledge/30-engine/{pattern_name}.md',
            f'',
            f'Purpose: {context["purpose"]}',
        ]

        if links:
            related = ", ".join(f"[[{link}]]" for link in links)
            code_lines.append(f'Related patterns: {related}')

        code_lines.extend([
            f'"""',
            f'',
            f'# Implementation based on [[{pattern_name}]]',
            f'# TODO: Fill in actual implementation',
            f'# Pattern preview (first 500 chars):',
            f'# {body[:500]}...',
            f'',
            f'def {context["function_name"]}():',
            f'    """Implement based on pattern above"""',
            f'    pass',
            f'',
            f'# TODO: Add error handling (see [[lesson-#]] for error handling best practices)',
        ])

        return "\n".join(code_lines)


# Demo: Show vault_reader in action
if __name__ == '__main__':
    print("== PatternAwareBuilder Demo")
    print("=" * 60)

    builder = PatternAwareBuilder()

    print(f"[OK] PatternAwareBuilder initialized")
    print(f"[INFO] Loaded {len(builder.patterns)} patterns from vault")
    print(f"[INFO] Available patterns: {builder.list_available_patterns()}")

    # Test reading a specific pattern
    pipeline = builder.get_pattern("pipeline-v2-6")
    if pipeline:
        print(f"\n[OK] Read pattern: pipeline-v2-6")
        print(f"   Version: {pipeline.get('frontmatter', {}).get('version', 'unknown')}")
        print(f"   Links: {pipeline.get('links', [])}")

        # Show dependencies
        deps = builder.get_pattern_dependencies("pipeline-v2-6")
        print(f"   Dependencies: {deps}")

    # Demo: Apply a pattern
    print("\n" + "=" * 60)
    print("-- Demo: Apply pattern to generate code")
    try:
        code = builder.apply_pattern("pipeline-v2-6", {
            "target_file": "src/my_module.py",
            "function_name": "process_weather_data",
            "purpose": "Process ERA5 precipitation data",
            "requirements": ["Handle missing data", "Convert mm to metres"]
        })
        print("[OK] Code generated:")
        print("-" * 60)
        print(code)
        print("-" * 60)
    except ValueError as e:
        print(f"[ERROR] Error: {e}")

    # Show search functionality
    print("\n" + "=" * 60)
    print("-- Search patterns by keyword:")
    matches = builder.search_patterns("pipeline")
    print(f"   Found {len(matches)} patterns containing 'pipeline': {matches}")