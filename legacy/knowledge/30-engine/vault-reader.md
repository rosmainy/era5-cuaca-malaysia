---
title: Vault Reader
tags: [implementation, engine, vault]
created: 2026-03-20
session: 23
status: active
---

# Vault Reader SOP

`VaultReader` is a core utility located in `src/utils/vault_reader.py` that provides direct file-system access to the Obsidian knowledge vault. It is designed to be a lightweight, dependency-free (optional YAML) way for agents to read, search, and parse knowledge patterns without requiring a running Obsidian REST API, though it supports it as a fallback.

## API Reference

### `read_note(filename: str, prefer_rest: bool = False) -> Dict[str, Any]`
Reads a markdown note from the vault and parses its structure.
- **Input**: Filename (e.g., `30-engine/pipeline-v2-6`), optional `prefer_rest` flag.
- **Output**: Dictionary containing:
    - `filename`: Original name.
    - `frontmatter`: Parsed YAML metadata.
    - `body`: Content after the frontmatter.
    - `links`: List of bidirectional `[[links]]` extracted from the body.
    - `source`: "local" or "rest".

### `list_notes(folder: str = "30-engine") -> List[str]`
Lists all notes in a specific folder.
- **Input**: Subfolder name within `knowledge/`.
- **Output**: Sorted list of stem names (without `.md`).

### `search_notes(query: str) -> List[str]`
Performs a case-insensitive keyword search across the entire vault.
- **Input**: Search query string.
- **Output**: List of relative paths to matching notes.

### `extract_links(text: str) -> List[str]`
Regex-based extraction of Obsidian bidirectional links.
- **Input**: Raw markdown text.
- **Output**: List of strings found inside `[[ ]]`.

## YAML Frontmatter Parsing
The reader handles YAML frontmatter by splitting the file content at the `---` delimiters. 
- If `PyYAML` is installed, it parses the metadata into a dictionary.
- If `PyYAML` is missing or parsing fails, it gracefully falls back to an empty dictionary and treats the content as raw text.

## REST-first, File-fallback Pattern
Following **Lesson #129**, the `VaultReader` implements a robust access pattern:
1. **REST Check**: If `prefer_rest=True`, it attempts to fetch via `http://127.0.0.1:27123`.
2. **File Fallback**: If REST fails (Connection Refused, Timeout) or is disabled, it reads directly from the `/mnt/c/...` filesystem.
3. **Warm-up**: This allows agents to work across both WSL (filesystem) and Windows (Obsidian API) environments seamlessly.

## Reference
- `src/utils/vault_reader.py`
- `src/utils/vault_api.py`
- [[pattern-injection]]
- [[file-tree-abstraction]]
