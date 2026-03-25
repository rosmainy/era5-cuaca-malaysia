---
name: falaktech-vault-reader
description: Programmatic access and parsing of the markdown knowledge vault for agent reasoning.
---
# SKILL: FalakTech Vault Reader
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Programmatic access to markdown knowledge vault.

## 1. Goal
Provide a Python API for agents to read, search, and extract knowledge from the Obsidian vault.

## 2. Implementation
- **Class:** `VaultReader` in `src/utils/vault_reader.py`.
- **Methods:** `read_note()`, `list_notes()`, `search_notes()`, `extract_links()`.
- **Handling:** YAML frontmatter parsing, Windows/Linux path normalization.

## 3. When to Use
- Building pattern-aware agents (using `PatternAwareBuilder`).
- Automating vault-to-code knowledge injection.
- Validating vault health and synchronization.

## 4. Successful Tests
- 31 tests passing (100% coverage for core functionality).
- Demo script successfully loads patterns into a builder loop.

## 5. Links
- [[vault-reader]]
- [[pattern-injection]]
- [[file-tree-abstraction]]
