---
tags: [sop, monitoring, synchronization]
role: File Tree Synchronization Monitor
agent: Junie
---

# SOP: File Tree Synchronization Monitoring

This SOP outlines the procedure for ensuring the PyCharm file system and Obsidian knowledge vault remain synchronized.

## Daily Checklist
- [ ] **Count Check:** Compare PyCharm file count with Obsidian node count.
- [ ] **Orphan Check:** Identify files with no incoming/outgoing links.
- [ ] **Broken Link Check:** Verify all `[[links]]` point to valid files.
- [ ] **Metadata Check:** Ensure new files have required YAML frontmatter.

## PyCharm Monitoring Commands
To count files in the knowledge vault via terminal:
```bash
find knowledge/ -type f -name "*.md" | wc -l
```

To find orphan files (basic check for files not mentioned in other files):
```bash
# Example logic for finding files not referenced by others
ls knowledge/**/*.md | xargs -I {} grep -L "{}" knowledge/**/*.md
```

## Obsidian Checks
- **File Explorer:** Total count should match PyCharm.
- **Graph View:** Look for "ghost" nodes (red/faded) which indicate broken links.
- **Filters:** Use Obsidian filters to hide noise and focus on domain nodes.

## Alert Triggers
- **Count Mismatch:** PyCharm count != Obsidian node count.
- **Ghost Files:** Links pointing to non-existent files.
- **Orphans:** Core files with 0 connections in Graph View.
- **Naming Violation:** Files not using `kebab-case.md`.

## Protocol on Breach
1. **Identify** the source of drift (deleted file, renamed node, manual edit).
2. **Fix** the drift (update links or restore files).
3. **Report** to Claude Web (Lead Brain) if synchronization cannot be restored automatically.
