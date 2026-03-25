---
name: falaktech-file-tree-monitoring
description: Ensuring synchronization and health between the IDE file tree and the Obsidian vault.
---
# SKILL: FalakTech File Tree Monitoring
**Version:** 1.0.0
**Status:** PRODUCTION
**Pattern:** Syncing PyCharm file tree and Obsidian knowledge vault.

## 1. Goal
Maintain a 100% synchronized and healthy knowledge vault between the IDE and the visual knowledge graph.

## 2. Responsibilities (Junie Monitor)
- **Count Check:** Compare PyCharm file count with Obsidian node count.
- **Orphan Check:** Identify nodes with 0 incoming/outgoing links.
- **Ghost Check:** Find links pointing to non-existent files.
- **Naming Check:** Ensure kebab-case.md convention is followed.
- **Metadata Check:** Verify all notes have required YAML frontmatter.

## 3. Protocol on Drift
1. **Identify** the source of drift (renamed file, deleted node).
2. **Fix** (update links or restore files).
3. **Notify** the Lead Brain if drift cannot be resolved automatically.

## 4. Triggers
- Any file creation in `knowledge/`.
- Major session completions.
- Monthly scheduled audits.

## 5. Links
- [[file-tree-monitoring]]
- [[file-tree-abstraction]]
