---
tags: [engine, junie, obsidian, vault, wsl]
status: active
created: 2026-03-28
---

# Junie Vault Integration Pattern

## Context
Junie (WSL) has FULL access to Obsidian vault via direct file system path.

## Vault Location
- Windows: `C:\Users\rosma\era5-cuaca-malaysia\knowledge`
- WSL: `/mnt/c/Users/rosma\era5-cuaca-malaysia\knowledge`

## Read Operations
```bash
# List all notes
find /mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge -name "*.md"

# Read specific note
cat /mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge/30-engine/pipeline-v2-6.md

# Search vault
grep -r "pattern" /mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge/

# Count notes
find /mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge -name "*.md" | wc -l
```

## Write Operations
```bash
# Create research note
echo "# Research Title\n\nContent here" > /mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge/00-inbox/junie-research.md

# Append to existing note
echo "\n## New Section" >> /mnt/c/Users/rosma/era5-cuaca-malaysia/knowledge/00-inbox/note.md
```

## Git Sync
- Obsidian Git plugin auto-commits changes every X minutes
- Junie can git pull to get latest vault updates
- Use .gitattributes to force LF line endings (prevent CRLF conflicts)

## Best Practices
- Always write to 00-inbox/ first (curation by Tuan later)
- Use descriptive filenames: junie-[topic]-[date].md
- Include YAML frontmatter with tags
- Link to related notes with [[wikilinks]]

## Constraints
- No REST API needed (WSL firewall blocks localhost:27123)
- Cross-OS file access has ~5-10% performance penalty (acceptable)
- Git handles conflict resolution automatically

## Related
- [[vault-reader]] — Python wrapper for Claude Code
- [[file-tree-abstraction]] — Core coordination pattern
- Lesson #129 — VaultBridge pattern
- Lesson #131 — Junie direct vault access
