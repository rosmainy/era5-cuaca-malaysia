"""
vault_reader.py — Direct file access to Obsidian knowledge vault

Claude Code uses this to read patterns without needing MCP.
Provides: read_note, list_notes, search_notes, extract_links

Since: Session 20 (Pattern Injection workflow)
"""

import os
import urllib.request
import urllib.error
import json
from pathlib import Path
import re
from typing import Dict, List, Any, Optional

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False

VAULT_PATH = Path("knowledge")
OBSIDIAN_REST_URL = "http://127.0.0.1:27123"


class VaultReader:
    """Read Obsidian vault files directly or via REST API.

    Provides static methods for accessing the knowledge vault.
    Supports local file read with optional REST API fallback for warm-up.
    """

    @staticmethod
    def _get_api_key() -> Optional[str]:
        """Get Obsidian API key from environment or .env file."""
        api_key = os.environ.get("OBSIDIAN_API_KEY")
        if not api_key:
            try:
                env_path = Path(".env")
                if env_path.exists():
                    with open(env_path, "r") as f:
                        for line in f:
                            if line.strip().startswith("OBSIDIAN_API_KEY="):
                                return line.strip().split("=", 1)[1].strip('"').strip("'")
            except Exception:
                pass
        return api_key

    @staticmethod
    def _rest_get(path: str) -> Optional[str]:
        """Internal helper for Obsidian REST API GET requests.
        
        Args:
            path: Vault relative path (e.g., "30-engine/pipeline-v2-6.md")
            
        Returns:
            File content as string, or None on failure (3s timeout).
        """
        api_key = VaultReader._get_api_key()
        if not api_key:
            return None

        url = f"{OBSIDIAN_REST_URL}/vault/{path.lstrip('/')}"
        req = urllib.request.Request(
            url,
            headers={"Authorization": f"Bearer {api_key}"}
        )

        try:
            with urllib.request.urlopen(req, timeout=3) as response:
                return response.read().decode("utf-8")
        except Exception:
            # Silent fallback per architecture
            return None

    @staticmethod
    def read_note(filename: str, prefer_rest: bool = False) -> Dict[str, Any]:
        """Read a markdown note from vault.

        Args:
            filename: Note name without .md extension, can include folder prefix
            prefer_rest: If True, attempts REST API before local file read

        Returns:
            Dictionary with keys:
            - filename: str
            - frontmatter: dict (YAML parsed)
            - body: str (content after frontmatter)
            - links: list of [[bidirectional links]] found in body
            - source: str ("local" or "rest")
        """
        content = None
        source = "local"
        file_path = VAULT_PATH / f"{filename}.md"

        # Try REST API if preferred
        if prefer_rest:
            content = VaultReader._rest_get(f"{filename}.md")
            if content:
                source = "rest"

        # Fallback to local file if REST failed or not preferred
        if content is None:
            if not file_path.exists():
                return {"error": f"Note not found: {filename}"}

            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            except Exception as e:
                return {"error": f"Error reading {filename}: {str(e)}"}

        if HAS_YAML and content.startswith('---'):
            parts = content.split('---', 2)
            if len(parts) >= 3:
                try:
                    frontmatter = yaml.safe_load(parts[1]) or {}
                    body = parts[2].strip()
                except yaml.YAMLError:
                    # Frontmatter parse failed, treat whole file as body
                    frontmatter = {}
                    body = content.strip()
            else:
                # Only one '---' or trailing '---', treat whole file as body
                frontmatter = {}
                body = content.strip()
        else:
            # No frontmatter or YAML disabled, treat whole file as body
            frontmatter = {}
            body = content.strip()

        return {
            "filename": filename,
            "frontmatter": frontmatter,
            "body": body,
            "links": VaultReader.extract_links(body),
            "source": source
        }

    @staticmethod
    def extract_links(text: str) -> List[str]:
        """Extract [[bidirectional links]] from text.

        Args:
            text: Markdown content to scan

        Returns:
            List of link targets (text inside [[]])

        Example:
            >>> links = VaultReader.extract_links("See [[pipeline-v2-6]] for details")
            >>> assert links[0] == "pipeline-v2-6"
        """
        pattern = r'\[\[([^\]]+)\]\]'
        return re.findall(pattern, text)

    @staticmethod
    def list_notes(folder: str = "30-engine") -> List[str]:
        """List all notes in a folder.

        Args:
            folder: Subfolder within vault (e.g., "10-agents", "20-codex")

        Returns:
            Sorted list of note filenames (without .md extension)
        """
        folder_path = VAULT_PATH / folder

        if not folder_path.exists():
            return []

        notes = []
        for file in folder_path.glob("*.md"):
            notes.append(file.stem)

        return sorted(notes)

    @staticmethod
    def search_notes(query: str) -> List[str]:
        """Search vault notes by keyword.

        Args:
            query: Search term (case-insensitive)

        Returns:
            List of matching note filenames (relative paths, no .md)

        Note:
            Searches entire vault recursively. May be slow on large vaults.
        """
        results = []
        query_lower = query.lower()

        try:
            for root, dirs, files in os.walk(VAULT_PATH):
                for file in files:
                    if file.endswith('.md'):
                        file_path = Path(root) / file
                        try:
                            with open(file_path, 'r', encoding='utf-8') as f:
                                content = f.read()
                                if query_lower in content.lower():
                                    # Return relative path without .md
                                    rel_path = file_path.relative_to(VAULT_PATH)
                                    results.append(str(rel_path.with_suffix('')))
                        except (UnicodeDecodeError, PermissionError) as e:
                            # Skip files that can't be read
                            continue
        except FileNotFoundError:
            # Vault directory doesn't exist yet
            return []

        return sorted(set(results))


# Test: Can Claude Code read vault?
if __name__ == '__main__':
    import sys
    from pathlib import Path
    # Add repo root to path when run directly
    sys.path.insert(0, str(Path(__file__).parent.parent.parent))

    reader = VaultReader()

    # Test 1: Read pipeline pattern
    pipeline = reader.read_note("30-engine/pipeline-v2-6")
    if "error" not in pipeline:
        print("[OK] Vault accessible")
        print(f"Pipeline has {len(pipeline['links'])} links")
    else:
        print("[ERROR] Vault not accessible")

    # Test 2: List available patterns
    patterns = reader.list_notes("30-engine")
    print(f"Available patterns: {patterns}")